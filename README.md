# FiveOps — DevOps and Enterprise Automation

**CMP6237 · Birmingham City University · BSc (Hons) Computing (Level 6 Top-up)**

**Client case:** Evolving Ltd

**Team Leader:** Yasin Mohammed Miah

**Status snapshot:** 26 November 2026 (main at `12e7093`); implementation is a coursework proof of concept, not a deployed production service.

## What FiveOps is building

FiveOps is a five-person DevOps team working on a small Flask support-ticket API and its delivery process. The expected flow is: a contributor pushes a branch → an independent reviewer checks the pull request → Jenkins runs tests and security gates → a versioned container image can be published and deployed → operational checks and evaluation evidence trace the result back to the change.

**Implementation status is deliberately separated from the target architecture.** `main` now contains the application and tests, a Jenkinsfile with Gitleaks, Docker Compose tests (coverage gate 80%), Bandit, image build, Trivy, GHCR publishing, an Ansible TEST deployment with automatic rollback, and a production approval stage that is off by default (`ENABLE_PRODUCTION_DEPLOY`). **Monitoring configuration is now merged** ([PR #42](https://github.com/fiveops-bcu/fiveops/pull/42)); live monitoring and notification delivery remain unverified. [PR #43](https://github.com/fiveops-bcu/fiveops/pull/43) reports a healthy TEST deployment of `b219a76` and a matching GHCR digest; the linked Jenkins build and complete release trace are still pending. **Outstanding:** Jenkins status reporting, a working production deployment, notification delivery, timed rollback drills, idle shutdown and measured results for targets 01–08.

## Team and contributions

| Member | Primary area |
|---|---|
| Yasin Mohammed Miah | Team Lead: repo governance, acceptance, evaluation and documentation |
| Arkadiusz Borkowski | CI/CD, Docker, Jenkins pipeline and build evidence |
| Abdisalan Mohamed | Vagrant/VirtualBox and Ansible infrastructure |
| Fadumo Ibrahim | Quality, secret scanning, security gates and access controls |
| Aissatou Diallo | Monitoring, alerting, rollback, idle-server scheduling and review support |

See [`docs/team-charter.md`](docs/team-charter.md) for the planned reviewer rotation, and the individual files under [`docs/contributions/`](docs/contributions/). Actual authorship remains as shown on GitHub: PR #6 (app/tests) was authored by Arkadiusz; PR #9 (Ansible playbooks) by Yasin and reviewed by Abdisalan.

## Repository layout

```text
app/                        Flask application, models and ticket routes
tests/                      Unit and PostgreSQL integration tests
Dockerfile                  Runtime container image
docker-compose.test.yml      PostgreSQL + pytest test services
Jenkinsfile                 Scans, tests, image build, GHCR push, TEST deploy, gated PROD
Vagrantfile                 Four Ubuntu 24.04 local VMs
ansible/inventory/           Vagrant/test/prod/monitoring inventories
ansible/playbooks/           Baseline, Jenkins installer, site, deploy (TEST) and deploy-prod
docs/                       Assessment records, sprint summaries, evidence, contributions
.github/                    Pull request template
requirements.txt            Application dependencies
requirements-dev.txt        Test and development dependencies
```

## Architecture — implemented and planned

```text
Developer branch → GitHub PR → review → protected main
                        |
                        v
              Jenkins multibranch job (planned shared host)
                        |
         checkout → Docker Compose + PostgreSQL tests (in Jenkinsfile)
                        |
         Gitleaks → Bandit → Docker image → Trivy (in Jenkinsfile)
                        |
              GHCR tagged image (reported TEST pull; complete release evidence pending)
                        |
      TEST deploy with rollback (in Jenkinsfile) → PROD (gated; fix pending)
                        |
             Prometheus/Grafana/Alertmanager (merged; live validation pending)
```

The four local Ubuntu VMs are defined in `Vagrantfile`:

| VM | Host-only IP | Memory | vCPU |
|---|---|---:|---:|
| Jenkins | 192.168.56.10 | 3072 MB | 2 |
| Test | 192.168.56.11 | 1536 MB | 1 |
| Production | 192.168.56.12 | 1536 MB | 1 |
| Monitoring | 192.168.56.13 | 2048 MB | 2 |

These private addresses work only with the relevant host-only VM network. Do not expose an unconfigured Jenkins controller publicly.

## Quick start — local Python

Prerequisites: Python 3.11+ (repository Docker images use Python 3.12), Git, and a working development environment.

```bash
git clone https://github.com/fiveops-bcu/fiveops.git
cd fiveops
python -m venv .venv
# Git Bash on Windows:
source .venv/Scripts/activate
# Linux/macOS:
# source .venv/bin/activate
python -m pip install -r requirements-dev.txt
export DATABASE_URL='sqlite:///fiveops-local.db' # Git Bash/Linux; demo only
python -m flask --app 'app:create_app()' run --host 127.0.0.1 --port 5000
```

For PowerShell, activate with `.venv\Scripts\Activate.ps1` and set `$env:DATABASE_URL='sqlite:///fiveops-local.db'` (and `$env:FIVEOPS_ADMIN_USERNAME`, `$env:FIVEOPS_ADMIN_PASSWORD` the same way). The app uses `DATABASE_URL` outside test mode; `app.create_app()` calls `db.create_all()` for this proof of concept. Use migrations and hardened secrets handling in a real service.

The first time, create an admin by setting two extra variables before starting Flask (choose your own password; never commit it):

```bash
export FIVEOPS_ADMIN_USERNAME='admin'
export FIVEOPS_ADMIN_PASSWORD='choose-a-long-password'
export SECRET_KEY="$(python -c 'import secrets; print(secrets.token_hex(32))')"
```

Then open `http://127.0.0.1:5000/`, sign in, and use **Administration** to create an individual account for each team member.

### Features

- **Login and roles:** individual staff accounts with hashed passwords, a sign-in page, session cookies for the dashboard and Bearer tokens for API clients. `agent` works tickets; `admin` also manages accounts, deletes tickets and reads the audit log. Supports evaluation target 04 (no shared logins, least privilege).
- **Tickets:** priority (`low`–`urgent`), assignment to an agent, description, comments, a ticket detail view, search and filters (status, priority, assignee, customer) and summary stats.
- **Audit log:** logins, failed logins, account changes and every customer/ticket change with who and when, to support traceability (target 03).
- **Dashboard:** sign-in page, ticket table with filters and search, detail panel with comments, and an admin panel for accounts and the audit log.

Main HTTP paths (full reference in [`docs/api.md`](docs/api.md)):

- Public: `GET /health` (503 if the DB is down), `GET /version`, `GET /metrics`, `GET /login`.
- Auth: `POST /auth/login`, `POST /auth/logout`, `GET /auth/me`.
- Signed in: `GET/POST /customers`, `GET/POST /tickets`, `GET/PATCH /tickets/<id>`, `GET/POST /tickets/<id>/comments`, `GET /stats`, `GET /users`.
- Admin: `DELETE /tickets/<id>`, `POST /users`, `PATCH /users/<id>`, `GET /audit`.

**Security limitation:** this is a coursework proof of concept. It has no rate limiting on sign-in, no password reset by email and no multi-factor login. Serve it over HTTPS with `SESSION_COOKIE_SECURE=true` and a fixed `SECRET_KEY` before exposing it beyond a lab network, and do not store real personal data.

## Run tests

```bash
python -m pytest --cov=app --cov-fail-under=80
```

The local unit test suite uses an in-memory SQLite database; the PostgreSQL integration test skips when `TEST_DATABASE_URL` is unset. For the complete Docker Compose test run, install Docker Desktop/Engine with Compose and run:

```bash
docker compose -f docker-compose.test.yml up --build \
  --abort-on-container-exit --exit-code-from tests
docker compose -f docker-compose.test.yml down -v --remove-orphans
```

Compose starts a disposable PostgreSQL instance, passes `TEST_DATABASE_URL`, and writes JUnit/Coverage reports into `reports/`. PR #4 contains **Arkadiusz's reported local** result of 13 tests and 97.09% coverage; this is not by itself a current independently verified Jenkins run.

## Provision Jenkins VM with Vagrant and Ansible

Host prerequisites: VirtualBox 7.x, Vagrant, enabled Intel VT-x/AMD-V and sufficient RAM (four VMs allocate approximately 8 GiB combined, plus host overhead).

```bash
vagrant validate
vagrant box add bento/ubuntu-24.04 --provider virtualbox
vagrant up jenkins
vagrant ssh jenkins -c 'systemctl is-active jenkins'
vagrant status
```

The `ansible_local` provisioner in `Vagrantfile` calls `ansible/playbooks/site.yml`, which imports `common.yml` and `jenkins.yml`. Both playbooks were merged in [PR #9](https://github.com/fiveops-bcu/fiveops/pull/9). Once installed, the lab Jenkins page is planned at `http://192.168.56.10:8080` **from the VM host laptop**.

The four-server build and second-run idempotence check have **not** been evidenced in this repository. When hardware permits, run `vagrant up`, record `vagrant status`, and `vagrant provision jenkins` with a complete `PLAY RECAP`. Investigate unexpected changes instead of assuming `changed=0`.

## Jenkins CI status and dependencies

The current `Jenkinsfile` runs Gitleaks, Docker Compose tests against PostgreSQL 17 (coverage gate 80%), Bandit, an image build tagged with the 7-character commit, and Trivy; on `main` it pushes the image to GHCR and deploys it to TEST with Ansible, then waits for approval before PROD when `ENABLE_PRODUCTION_DEPLOY` is ticked. Still to do and evidence: Jenkins commit statuses on GitHub PRs (so `protect-main` can require them), the PROD stage's database secret and rollback, pinned scanner versions on the Jenkins server, and a linked Jenkins run for one traced release.

Credentials and vault files must **never** be committed in plaintext. Jenkins credentials, environment-level vaults and access matrix remain a Fadumo/Arkadiusz security task. Note that membership of the Docker group grants very high privileges; isolate CI jobs before any internet-facing deployment.

## Assessment evidence and plans

- [`docs/README.md`](docs/README.md) — complete document index
- [`docs/sprints/sprint-2.md`](docs/sprints/sprint-2.md) — Checkpoint 2 goal, verified PRs, slippage and replan
- [`docs/evaluation.md`](docs/evaluation.md) — business targets **01–08**, methods, pass marks and evidence register
- [`docs/feedback-log.md`](docs/feedback-log.md) — Viva 1 feedback template; original feedback not yet provided
- [`docs/risk-log.md`](docs/risk-log.md) and [`docs/decision-log.md`](docs/decision-log.md)
- [`docs/definition-of-done.md`](docs/definition-of-done.md) and [`docs/team-charter.md`](docs/team-charter.md)

**Project status is evidence-based.** The presence of YAML, Jenkinsfile, screenshots or approved PRs does not automatically demonstrate a successful Jenkins, VM, monitoring or deployment trial.

### Environment-specific deployment public key

The common Ansible provisioning playbook supports the
deploy_public_key_file variable for environment-specific
SSH public-key selection.

Example for VMware TEST:

```bash
ansible-playbook \
  -i ansible/inventory/test/hosts.ini \
  ansible/playbooks/common.yml \
  --limit test \
  -u deploy \
  -e ansible_host=192.168.174.129 \
  -e "deploy_public_key_file=$HOME/.ssh/id_ed25519_fiveops_deploy.pub"
```

Replace the IP address and public-key path as appropriate.
Use only a verified public key, never a private key.
Public-key selection is mandatory. No implicit legacy
key fallback is permitted.

Vagrant ansible_local provisioning accepts separate
environment variables for each VM:

- FIVEOPS_TEST_PUBLIC_KEY_FILE
- FIVEOPS_PROD_PUBLIC_KEY_FILE
- FIVEOPS_JENKINS_PUBLIC_KEY_FILE
- FIVEOPS_MONITORING_PUBLIC_KEY_FILE

Each must reference an approved absolute public-key
path accessible inside the corresponding guest VM.

Verify the selected key against the approved Jenkins
credential before provisioning. Production requires
a separately verified production key.

#### Validation - 27 November 2026

- Original check mode: changed=1.
- Corrected check mode: changed=0.
- First provisioning run: ok=6, changed=0, failed=0.
- Second provisioning run: ok=6, changed=0, failed=0.
- Application health: OK.
- Application version: 12e7093.

Existing TEST baseline idempotency verified.
Fresh VM rebuild verification remains outstanding.

### Mandatory deployment public-key validation

Following peer-review feedback on 27 November 2026,
the implicit legacy public-key fallback was removed.

Infrastructure provisioning now requires an explicit
absolute public-key path and validates the selected
OpenSSH public key before configuration tasks execute.

The Jenkins application deployment workflow continues
to use its environment-specific SSH credentials.

Verified TEST results:

| Test | Result |
|---|---|
| Missing public-key variable | Rejected, exit code 2 |
| Negative test | changed=0, failed=1 (expected) |
| Positive check mode | ok=10, changed=0, failed=0 |
| Actual run 1 at 20:50:52 UTC | ok=10, changed=0, failed=0 |
| Actual run 2 at 20:51:14 UTC | ok=10, changed=0, failed=0 |
| Application health | Healthy |
| Application version | f00e601 |

The TEST public-key fingerprint was verified against
the active Jenkins TEST SSH credential.

Production credential verification and fresh Vagrant
provisioning remain outstanding. Key format validation
does not replace environment-specific fingerprint approval.

## Latest validation update — 28 November 2026

Jenkins main Build #24 successfully completed application
testing, security scanning, GHCR publication and TEST
deployment for commit 246d2c4.

All 13 automated tests passed with 97.09% coverage.

Three controlled TEST rollback drills completed in 15,
15 and 14 seconds. TEST infrastructure idempotency was
also demonstrated through repeated provisioning runs.

Production runtime validation, GitHub commit-status
reporting, wider access-control verification, live alert
notification testing and scheduled shutdown remain
outstanding.

See the updated [evaluation](docs/evaluation.md) and
[release trace](docs/evidence/release-trace-target-01-03-06.md)
for the current acceptance assessment.

## Quality gate validation - 28 November 2026

GitHub commit-status reporting has been restored.
The Jenkins PR status check is now mandatory under
the active protect-main ruleset.

Controlled baseline, failure and recovery testing
was completed through PR #56.

Failed application tests prevented subsequent image
publication and deployment.

See [Target 06 validation evidence](docs/evidence/target-06/README.md).
