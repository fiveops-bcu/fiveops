"""Read-only, opt-in Jenkins diagnostics for FiveOps administrators."""
import base64
import http.client
import json
import os
import re
import ssl
from datetime import datetime, timezone
from urllib.parse import quote, urlencode

from flask import Blueprint, jsonify
from .auth import login_required

bp = Blueprint("jenkins_status", __name__)
DEFAULT_JOB = "FiveOps-Pipeline"
LIMIT = 65536
RESULTS = {"SUCCESS", "FAILURE", "UNSTABLE", "ABORTED", "NOT_BUILT"}
STAGE_RESULTS = RESULTS | {"IN_PROGRESS", "PAUSED_PENDING_INPUT", "NOT_EXECUTED", "QUEUED"}


class JenkinsReply(Exception):
    def __init__(self, status):
        self.status = status


def configured_host():
    host = os.environ.get("FIVEOPS_JENKINS_HOST", "").strip().lower()
    if not host:
        return None
    labels = host.split(".")
    if (len(host) > 253 or len(labels) < 2
            or not all(re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", label)
                       for label in labels)
            or labels[-1].isdigit()):
        raise ValueError("invalid Jenkins host")
    return host


def controller_origin():
    try:
        host = configured_host()
    except ValueError:
        return None
    return f"https://{host}" if host else None


def read_json(host, path, identity=None):
    # Pinned host, normal certificate verification, GET only, no redirects.
    conn = http.client.HTTPSConnection(host, timeout=4)
    try:
        headers = {"Accept": "application/json"}
        if identity:
            pair = ("%s:%s" % identity).encode("utf-8")
            headers["Authorization"] = "Basic " + base64.b64encode(pair).decode("ascii")
        conn.request("GET", path, headers=headers)
        reply = conn.getresponse()
        if reply.status != 200:
            raise JenkinsReply(reply.status)
        if "application/json" not in reply.getheader("Content-Type", "").lower():
            raise ValueError("unexpected response type")
        body = reply.read(LIMIT + 1)
        if len(body) > LIMIT:
            raise ValueError("response too large")
        value = json.loads(body)
        if not isinstance(value, dict):
            raise ValueError("unexpected JSON")
        return value
    finally:
        conn.close()


def identity_and_job():
    username = os.environ.get("FIVEOPS_JENKINS_USER", "").strip()
    token = os.environ.get("FIVEOPS_JENKINS_TOKEN", "").strip()
    job = os.environ.get("FIVEOPS_JENKINS_JOB", DEFAULT_JOB).strip()
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9 ._+()\-]{0,99}", job):
        raise ValueError("invalid job name")
    if bool(username) != bool(token) or ":" in username or any(
        ord(c) < 32 for c in username + token
    ) or len(username) > 160 or len(token) > 256:
        raise ValueError("incomplete credentials")
    return ((username, token) if username else None), ("/job/" + quote(job, safe="") + "/job/main/")


def failed_request(status, identity):
    if status in (401, 403):
        return ("read_denied", "Jenkins responded but denied build read access (HTTP %d)." % status,
                "Check the private read-only Jenkins account and job permissions."
                if identity else "Set up a private read-only Jenkins account and token to display builds.")
    if status == 404:
        return ("job_not_visible", "The configured main job was not found or isn't visible (HTTP 404).",
                "Check the exact Jenkins job name, the main branch job, and Job/Read access.")
    if 300 <= status < 400:
        return ("redirect", "Jenkins returned a redirect instead of build data.",
                "Check the configured job and API sign-in. Redirects are not followed.")
    if status >= 500:
        return ("jenkins_error", "Jenkins or its proxy returned a server error (HTTP %d)." % status,
                "Open Jenkins directly and check the controller and proxy.")
    return ("request_error", "Jenkins returned HTTP %d." % status, "Open Jenkins directly to investigate.")


def safe_builds(data, job_path, origin):
    builds = data.get("builds")
    if not isinstance(builds, list):
        raise ValueError("missing build list")
    result = []
    for row in builds[:5]:
        if not isinstance(row, dict) or type(row.get("number")) is not int or not 0 < row["number"] < 2**31:
            continue
        number, reported = row["number"], row.get("result")
        state = "RUNNING" if row.get("building") is True else (
            reported if isinstance(reported, str) and reported in RESULTS else "UNKNOWN")
        stamp = row.get("timestamp")
        when = (datetime.fromtimestamp(stamp / 1000, timezone.utc).isoformat()
                if type(stamp) is int and 0 < stamp < 4102444800000 else None)
        duration = row.get("duration")
        result.append(dict(number=number, result=state, when=when,
                           duration_seconds=round(duration / 1000, 1) if type(duration) is int and 0 <= duration < 2**53 else None,
                           console=origin + job_path + str(number) + "/console"))
    return result


def safe_stages(data):
    stages = data.get("stages")
    if not isinstance(stages, list):
        raise ValueError("missing stage list")
    return [{"name": row["name"][:100], "status": row["status"]} for row in stages[:30]
            if isinstance(row, dict) and isinstance(row.get("name"), str)
            and isinstance(row.get("status"), str) and row["status"] in STAGE_RESULTS]


@bp.get("/admin/jenkins/status")
@login_required("admin")
def status():
    out = dict(state="unknown", message="Not checked.", next_step="", builds=[], stages=[], stage_note="")
    try:
        host = configured_host()
        identity, job_path = identity_and_job()
    except ValueError:
        out.update(state="setup_error", message="The local Jenkins read settings are incomplete or invalid.",
                   next_step="Check the configured HTTPS hostname, job and paired read-only credentials.")
    else:
        if host is None:
            out.update(state="disabled", message="Jenkins checks are not configured.",
                       next_step="Set FIVEOPS_JENKINS_HOST on the application server to enable read-only checks.")
            response = jsonify(out)
            response.headers["Cache-Control"] = "no-store"
            return response
        query = urlencode({"tree": "builds[number,result,building,timestamp,duration]{0,5}"})
        try:
            out["builds"] = safe_builds(read_json(host, job_path + "api/json?" + query, identity), job_path, f"https://{host}")
        except JenkinsReply as exc:
            out["state"], out["message"], out["next_step"] = failed_request(exc.status, identity)
        except ssl.SSLError:
            out.update(state="tls_error", message="Could not verify the Jenkins HTTPS certificate.",
                       next_step="Check the configured hostname and certificate. Do not bypass verification.")
        except (OSError, http.client.HTTPException):
            out.update(state="unreachable", message="Could not reach Jenkins from this PC.",
                       next_step="Check that the app server can reach the configured Jenkins controller.")
        except (ValueError, UnicodeError):
            out.update(state="invalid_response", message="Jenkins did not return the expected build JSON.",
                       next_step="Open Jenkins directly and check the job or proxy.")
        else:
            builds = out["builds"]
            out.update(state="available", message="Jenkins build read access verified.")
            if not builds:
                out["next_step"] = "No builds were returned. Check the branch scan in Jenkins."
            else:
                latest = builds[0]
                if latest["result"] in {"FAILURE", "UNSTABLE", "ABORTED", "NOT_BUILT"}:
                    out["next_step"] = "Open the latest build console and find the first failing or skipped stage."
                try:
                    out["stages"] = safe_stages(read_json(host, job_path + str(latest["number"]) + "/wfapi/describe", identity))
                    if not out["stages"]:
                        out["stage_note"] = "No stage results returned for the latest build."
                except (JenkinsReply, OSError, ValueError, http.client.HTTPException):
                    out["stage_note"] = "Stage details unavailable. The build console is the source for full errors."
    response = jsonify(out)
    response.headers["Cache-Control"] = "no-store"
    return response
