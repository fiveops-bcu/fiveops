# FiveOps evaluation plan — targets 01–08

**Owner:** Yasin Mohammed Miah

**Checkpoint 2 baseline:** 20 November 2026

**Status (reviewed 24 November 2026):** Assessment methods, pass marks and owners are defined. **None of targets 01–08 is yet verified as passed**. Partial platform and test observations are listed below without being misrepresented as complete deployment or drill results.

| ID | Business need | Repeatable method | Pass criterion | Accountable owner(s) | Evidence to capture | Result |
|---|---|---|---|---|---|---|
| **01** | Repeatable deployment under 20 minutes | From a traceable commit, time build/test/scan/image/deploy/health; exclude only documented human approval waiting time | **Under 20 minutes** elapsed | Arkadiusz, Abdisalan | Jenkins stage timestamps, PR, image tag, service health and stopwatch log | **Pending** |
| **02** | Roll back a defective release within 10 minutes | Carry out **three** timed rollback drills using an earlier tested image | Slowest of three drills **under 10 minutes** | Aissatou | Three drill timestamps, old/new image tags and service health | **Pending** |
| **03** | Every production change is traceable | For every release, trace commit → PR → named review → passing checks → image tag → `/version` or deployment record | **Every release traceable** with no missing link | Yasin | PR links, Jenkins logs, registry and `/version` | **Pending** |
| **04** | No shared administrator accounts; least privilege | Audit GitHub, Jenkins and VM users/groups; verify individual accounts and 2FA wherever supported | No shared administrator logins; appropriate least privilege and team 2FA | Fadumo | Redacted access matrix and account audit | **Pending** |
| **05** | Servers reproducible from source | Provision each VM from versioned Ansible; run provisioning twice and rebuild one VM | Second run `changed=0` and rebuild restores expected services | Abdisalan | Vagrant status, two Ansible PLAY RECAP outputs, rebuild log | **Pending** |
| **06** | No deployment without passing tests | Inspect every release against the associated tests, coverage and pipeline decision | No release without green tests; coverage **≥80%** | Fadumo, Yasin | Jenkins build history, JUnit and coverage XML | **Pending** |
| **07** | Failure alert within five minutes | Stop app or simulate outage and time three independent alerts to team channel | Each of three alerts arrives **within 5 minutes** | Aissatou | Alertmanager/Prometheus times, notification timestamps | **Pending** |
| **08** | Non-production machines off when idle | Observe automated test-VM shutdown and collect nightly scheduled job history | Test VM switches off on the agreed nightly schedule | Aissatou | Scheduler job history and VM power state | **Pending** |

## Measurement register (fill with actual data only)

| Trial date | Target ID | Commit / deployed image | Started (UTC) | Ended (UTC) | Net elapsed | Outcome | Evidence URL | Tested by |
|---|---|---|---|---|---|---|---|---|
| Pending | 01–08 | — | — | — | — | Not run / not evidenced | — | — |

## Interim observations reviewed on 24 November 2026 (not full target passes)

| Related target | Recorded observation | Evidence and limitations | Target result |
|---|---|---|---|
| **05 — Infrastructure repeatability** | Abdisalan's 24 November contribution update reports an Ansible idempotency run on the **VMware test VM** with **6 successful tasks, 0 changes, 0 failures and 0 unreachable hosts**. | [PR #23](https://github.com/fiveops-bcu/fiveops/pull/23) is a reviewed and merged **contribution statement**, not a linked raw Ansible PLAY RECAP. The planned four-VM provision and rebuilt-VM restoration have not been evidenced; request command output/screenshots and a second full-run log. | **Pending — partial reported evidence only** |
| **06 — Test gate** | Arkadiusz reports Jenkins build #2 with **13 passing tests** and **97.09% coverage**; the associated image build was also reported successful. | [Issue #16](https://github.com/fiveops-bcu/fiveops/issues/16) records results for branch `ArkadiuszB850414-patch-2`, commit `163ff26ce7d377328020132a1538f859e27a1828`. An independently accessible Jenkins build URL, attached XML reports and proof that deployment is blocked on a failing build remain outstanding. | **Pending — partial reported evidence only** |

**Not performed or evidenced:** no end-to-end deployment timing trial (01), three rollback drills (02), complete release trace (03), full access audit (04), fully verified deployment gate (06), three alert timing trials (07), or nightly test-VM shutdown validation (08). Do not fill the main measurement register with invented trial dates or elapsed times. After the responsible member performs a drill, record its actual UTC timestamps, target, environment, result and evidence URL and then assess it against the defined pass criterion.

## Protocol for target 01 — end-to-end deployment timing

1. Choose a reviewed PR and record its merge commit (or the allowed triggering commit), test environment and baseline application version.
2. Record the timer start at the agreed point in the pipeline; if subtracting human approval wait, preserve both the raw and excluded time spans.
3. Capture checkout, Gitleaks, tests/coverage, Bandit, Docker build, Trivy, GHCR push, deployment and health-check timestamps separately. If a stage is not implemented, the complete target is **not met**, not assumed.
4. Record the timer finish only when the deployed service answers the documented health/version checks.
5. Calculate `elapsed = finish − start − documented approval wait`; identify network/cold-start and other limitations.
6. Store screenshots/logs with secrets redacted under `docs/evidence/` and link the source build URL.

## Evaluation limitations — original 20 November baseline (retained for history)

- A [Docker/PostgreSQL local-test evidence document](evidence/arkadiusz-docker-tests.md) reports 13 passing tests and 97.09% coverage; this is **not** a verified hosted Jenkins gate or end-to-end deployment timing.
- The current `Jenkinsfile` on `main` contains checkout and Docker test stages; full security scans, image publishing, and automated deployment are not evidenced in that file.
- `Vagrantfile`, `common.yml` and `jenkins.yml` are versioned, but a successful four-VM provision, second `changed=0` run and deployment timing are not evidenced in the inspected repository.
- The operations monitoring, three rollback drills and nightly idle shutdown remain to be demonstrated.

## Acceptance and reporting

Record the method, actual inputs, date, output and failures (including failed runs). A result passes only if the corresponding target is measured and supported by a traceable file or log. Use the target IDs in sprint retrospectives and the final Viva 2 demonstration.

## Evaluation update — 28 November 2026

This update supersedes the earlier interim assessment
where newer evidence is available. Historical observations
are retained for traceability.

| Target | Updated result | Evidence and limitations |
|---|---|---|
| 01 | PASS (TEST) | PR #57 and Jenkins Build #32 demonstrated deployment in 165.111 seconds against the 1200-second threshold. Evidence merged through PR #58. Production remains unverified. |
| 02 | PASS (TEST) | Three rollback drills completed in 15, 15 and 14 seconds. Slowest recovery was 15 seconds, below the 600-second threshold. |
| 03 | Partial | Main Build #24 records commit 246d2c4, successful GHCR publication and TEST deployment. Complete production release trace remains outstanding. |
| 04 | Partial | Individual access and deployment credentials have been reviewed. Jenkins least-privilege permissions and wider account audit remain outstanding. |
| 05 | Partial | Two actual TEST provisioning runs returned changed=0. Fresh VM rebuild and full infrastructure validation remain outstanding. |
| 06 | PASS (controlled validation) | PR #56 demonstrated baseline success, intentional test failure, deployment prevention and recovery. Coverage reached 97.09%. Mandatory Jenkins checks are active. Evidence merged through PR #57. Release-wide compliance remains unverified. |
| 07 | Pending | Monitoring configuration exists. Three timed alert notification trials remain outstanding. |
| 08 | Pending | Automated scheduled TEST shutdown has not been evidenced. |

### Rollback evaluation

- Diagnostic job: FiveOps-TEST-Rollback-Drill.
- Build #1: 15 seconds, PASS.
- Build #2: 15 seconds, PASS.
- Build #3: 14 seconds, PASS.
- Average: 14.67 seconds.
- Slowest: 15 seconds.
- Restored release: 55b27ab.
- Application health and database readiness confirmed.
- Scope: existing TEST infrastructure, not full disaster recovery.

### Supporting evidence

- [Platform contribution](contributions/abdisalan.md)
- [CI/CD contribution](contributions/arkadiusz.md)
- [Security contribution](contributions/fadumo.md)
- [Operations contribution](contributions/aissatou.md)
- [Rollback documentation](operations/rollback.md)
- [Jenkins main Build #24](https://win-d52ppdakv0f.tailc7815e.ts.net/job/FiveOps-Pipeline/job/main/24/)

Production deployment remains unverified. Security policy
compliance does not establish that the container is free
of vulnerabilities. Gitleaks negative testing remains
inconclusive.


## Security and quality evaluation update — 28 November 2026

**Contributor:** Fadumo Ibrahim — Quality and Security Engineer

### Target 04 — Access control and least privilege

**Result: Pending — partially verified.**

An access-control review was conducted across the available GitHub and Jenkins configurations. Individual GitHub account access and personal two-factor authentication were confirmed. Jenkins account permissions, authorization settings and credential identifiers were also inspected.

The review identified that further verification of Jenkins permissions, credential scope, repository administration controls, team-wide two-factor authentication and VM users/groups is required.

Although progress has been made towards individual accountability and secure credential management, the available evidence does not demonstrate that all shared administrator access has been eliminated or that least privilege is consistently enforced.

### Target 06 — Testing and deployment gates

**Result: Pending — positive validation and controlled negative-test evidence available.**

On 27 November 2026, Jenkins main Build #19 successfully completed the integrated pipeline using commit `12e70937b49220f2f6c822003a1c45fd9a76b2a7`.

The build completed in approximately 58 seconds, with 13 passing tests and no reported test failures. Gitleaks, Bandit and Trivy security gates completed successfully under the configured scanning policies.

The Docker image was published to GHCR and successfully deployed to the TEST environment through Ansible. Application health verification passed, with no failed or unreachable hosts reported.

Production deployment was not enabled during this validation. Therefore, the result does not establish production deployment compliance or demonstrate that every release satisfies the minimum 80% coverage requirement.

### Security validation results

| Security control | Method | Observed result |
|---|---|---|
| Gitleaks | Repository and Git history scanning | No secrets detected during the successful baseline scan |
| Bandit | Python static application security testing | Baseline passed; controlled negative Build #2 failed and recovery Build #3 succeeded |
| Trivy | Container image vulnerability scanning | No blocking HIGH or CRITICAL vulnerabilities under the configured policy |
| TEST deployment | Automated Ansible deployment and health verification | Successful |
| Gitleaks negative test | Synthetic credentials introduced on an isolated test branch | Inconclusive; expected blocking behaviour was not demonstrated |
| Access control | GitHub and Jenkins configuration review | Partially verified |

### Critical evaluation and remaining risks

The integrated security gates improve release assurance by identifying potential security issues before image publication and deployment. Automated scanning also reduces dependence on manual inspection and provides repeatable evidence for release decisions.

However, a successful security scan does not guarantee that the application is free from vulnerabilities or exposed credentials. Unfixed container vulnerabilities remain a residual risk and require continued monitoring.

Further work should include validating Gitleaks blocking behaviour with an appropriate synthetic test fixture, completing the access-control audit and confirming that sensitive information is not exposed in centralised application logs.

These limitations prevent Target 04 and Target 06 from being recorded as fully satisfied at this stage.

### Evidence and traceability

- [Security pipeline implementation — PR #26](https://github.com/fiveops-bcu/fiveops/pull/26)
- [Security validation task — Issue #19](https://github.com/fiveops-bcu/fiveops/issues/19)
- [Individual contribution update — PR #47](https://github.com/fiveops-bcu/fiveops/pull/47)
- [Final security validation — PR #53](https://github.com/fiveops-bcu/fiveops/pull/53)
- [Individual security contribution record](contributions/fadumo.md)
- Jenkins main Build #19 and archived security reports.
- Bandit negative Build #2 and recovery Build #3.
- Gitleaks isolated negative-test build results.

Raw build reports and redacted screenshots should be linked under `docs/evidence/` following the agreed team evidence-naming convention.

Deliberately introduced security test fixtures must remain isolated from the main branch.

## Team Leader quality-gate validation - 28 November 2026

| Target | Updated assessment |
|---|---|
| 04 | Partial - restricted GitHub credentials and active branch protection verified. Wider access audit remains outstanding. |
| 06 | Controlled experiment PASS - successful baseline, intentional application-test rejection and successful recovery demonstrated. |

Jenkins main Build #31 completed successfully in 39 seconds.

PR #56 demonstrated:

- Build #1: 13 passing tests.
- Build #2: 13 passing tests and one intentional failure.
- Image publication and deployment skipped after failure.
- GitHub received the failed required Jenkins status.
- Build #3: successful recovery with 13 passing tests.

The protect-main ruleset requires:
continuous-integration/jenkins/pr-head

The HTTP 403 reporting issue was resolved in the
observed validation runs.

Full release-wide Target 06 compliance remains subject
to final assessment. Production validation and the
wider access-control audit remain outstanding.

See [Target 06 evidence](evidence/target-06/README.md).

## Consolidated evaluation — 29 November 2026

This assessment supersedes older status statements.
Historical observations are retained for traceability.

| Target | Current result | Evidence |
|---|---|---|
| 01 | PASS (TEST) | Build #32: 165.111 seconds. See [evidence](evidence/target-01/README.md). |
| 02 | PASS (TEST) | Three rollback drills: 15, 15 and 14 seconds. See [operations results](operations/evaluation-results.md). |
| 03 | TEST trace demonstrated; overall partial | PR #67 contains 20 screenshots. Production and every-release traceability remain unverified. See [evidence](evidence/target-03/README.md). |
| 04 | PARTIAL | Organisation 2FA enforced; 5/5 members verified. Jenkins permissions, credentials and VM access audit outstanding. |
| 05 | PARTIAL | Two reported Ansible runs returned changed=0. Fresh rebuild and original provisioning logs outstanding. |
| 06 | PASS (controlled experiment) | Failed tests prevented deployment. Build #38 recorded 21 passing tests and 97.66% coverage. Release-wide compliance remains unverified. |
| 07 | PARTIAL | Monitoring operational and synthetic Discord notification received. Three timed controlled alert trials remain outstanding. |
| 08 | PARTIAL | Shutdown implementation and preparation exist. Actual scheduled VM power-off remains unverified. |

### Target 04 supporting evidence

- [GitHub 2FA verification](https://github.com/fiveops-bcu/fiveops/pull/54#issuecomment-7259773189)
- [Access audit](evidence/fadumo-target04-access-audit.md)
- [Secrets inventory](secrets-inventory.md)
- [Security contribution](contributions/fadumo.md)

### Target 05 supporting evidence

- [Infrastructure evidence](evidence/target-05/README.md)
- [Platform contribution](contributions/abdisalan.md)
- [PR #63](https://github.com/fiveops-bcu/fiveops/pull/63)

### Target 07 supporting evidence

- [Operational results](operations/evaluation-results.md)
- [Centralised logging](operations/centralised-logging.md)
- [Operations contribution](contributions/aissatou.md)
- [PR #60](https://github.com/fiveops-bcu/fiveops/pull/60)

### Target 08 supporting evidence

- [Shutdown documentation](operations/idle-shutdown.md)
- [Ansible playbook](../ansible/playbooks/idle-shutdown.yml)
- [Jenkins pipeline](../jenkins/idle-shutdown.Jenkinsfile)
- [CI/CD contribution](contributions/arkadiusz.md)
- [PR #65](https://github.com/fiveops-bcu/fiveops/pull/65)
- [PR #66](https://github.com/fiveops-bcu/fiveops/pull/66)

No unperformed test is recorded as passed.
Production acceptance remains unverified.


## Target 04 — Independent Jenkins account verification, 3 December 2026

**Result: Partial.** The individual Jenkins account `yasin` could open the dashboard, the FiveOps `main` build history, and successful [build #50](https://win-d52ppdakv0f.tailc7815e.ts.net/job/FiveOps-Pipeline/job/main/50/) for revision `30fd86c`. This verified an existing authenticated session. A fresh password sign-in was outside the observed checks.

| Check | Observed result |
|---|---|
| Dashboard and individual account | Dashboard opened and Jenkins identified the signed-in user as `yasin`. |
| Pipeline history and build results | The `main` history listed builds #50 and #49. Build #50 opened and showed Success. |
| Global security settings | `/manage/configureSecurity/` redirected to Jenkins sign-in. The settings page did not open. |
| Credential administration | `/manage/credentials/` redirected to Jenkins sign-in. The credential administration page did not open. |
| Pipeline configuration | `/job/FiveOps-Pipeline/configure` redirected to Jenkins sign-in. The job configuration page did not open. |

The dashboard still recognised `yasin` after the route checks. The redirects establish the observed browser restriction for these routes. Jenkins displayed a sign-in page, so no explicit permission error or HTTP 403 is claimed. The implementer separately reported verifying administrator access, the server-side project-based matrix and service availability. The independent checks covered this account and these pages. Wider verification of shared administrator access, credential scope and VM access remains open.

Screenshot evidence for the dashboard, pipeline history, build #50 and the three restricted routes is attached to [PR #74](https://github.com/fiveops-bcu/fiveops/pull/74#issue-6767324657).

Follow-up Step 3 evidence: Yasin supplied a screenshot of `/manage/` displaying **Access Denied** for `yasin`. Jenkins identifies `Overall/Manage` or `Overall/Administer` as required. This confirms the application-level denial after the earlier sign-in redirect. The screenshot does not expose the HTTP status. See [T04_29_Yasin_Admin_Access_Denied.png](https://github.com/user-attachments/assets/c5fede40-a2e1-4178-b352-3eae84fbed9d).

Follow-up Step 4 evidence: Yasin supplied a screenshot of `/configureSecurity/` displaying **Access Denied** for `yasin` because `Overall/Administer` is missing. The screenshot confirms the application-level denial. The HTTP status is not visible. See [T04_30_Yasin_Security_Access_Denied.png](https://github.com/user-attachments/assets/18a24b55-0ca0-4c2b-b965-72dded3d7350).

Follow-up Step 5 evidence: Yasin supplied a screenshot of `/job/FiveOps-Pipeline/configure` displaying **Access Denied** for `yasin` because `Job/Configure` is missing. The HTTP status is not visible. See [T04_31_Yasin_Pipeline_Configuration_Denied.png](https://github.com/user-attachments/assets/a6862449-1cce-4361-a0aa-bfd87e6a4bd5).

Follow-up Step 6 evidence (PASS): Jenkins showed **Access Denied** for `yasin` at `/credentials/` because `Credentials/View` is missing. This confirms denial on the shared credentials route. The personal store was outside the check and the screenshot does not show the HTTP status. See [T04_32_Yasin_Credentials_Access_Restricted.png](evidence/T04_32_Yasin_Credentials_Access_Restricted.png).

## Target 07 — Final alert timing evaluation, 4 December 2026

**Accountable owner:** Aissatou Diallo

**Environment:** TEST and Monitoring VMs.

**Application version:** `64a5128`

Three controlled application-outage trials were conducted to validate automated failure detection, Discord notifications and service recovery.

| Trial | Application stopped (UTC) | Discord FIRING (UTC) | Approximate delay | Result |
|---|---|---|---|---|
| 1 | 00:49:19.137 | 00:50 | 41 seconds | Provisional PASS |
| 2 | 01:10:00.145 | 01:11 | 60 seconds | PASS |
| 3 | 01:27:02.909 | 01:28 | 57 seconds | PASS |

All three recorded alert delays support meeting the five-minute acceptance criterion. Delays are approximate because the recorded Discord timestamps have minute-level precision.

Prometheus detected application failures, Alertmanager processed the alerts, and Discord received failure and recovery notifications. Following restoration, probe_success returned to 1 and active alerts cleared.

Aissatou monitored the alert lifecycle, captured monitoring evidence and evaluated notification timings. Abdisalan performed the controlled application stops and restarts and supplied supporting infrastructure evidence.

**Accountable owner's recorded result:** PASS (TEST). All three controlled alert notification trials met the five-minute acceptance criterion. The original Trial 1 application-stop timestamp has now been verified using supporting PowerShell evidence supplied by Abdisalan.
**Evidence:** Supporting screenshots and trial results are stored under `docs/evidence/`.

**Limitations:** Discord notification timestamps have minute-level precision; therefore, recorded alert delays are approximate. Application restoration was performed manually. Production monitoring and automated recovery were not validated.

### Target 07 - Supplementary platform retest evidence

**Platform retest result: Two confirmed passes and one provisional pass.**

Three coordinated TEST application failure trials were conducted
by Abdisalan and Aissatou.

| Trial | Alert delivery upper bound | Result |
|---|---:|---|
| 1 | 101.825 seconds | PASS |
| 2 | 120.578 seconds | PASS |
| 3 | 117.740 seconds | Provisional PASS |

Acceptance threshold: 300 seconds per trial.

Application recovery, Discord resolution notifications and final
Prometheus alert clearance were verified.

Trial 3 firing timestamp requires final UTC confirmation.
Production remained isolated from the controlled tests.

Evidence: [December Target 07 retest](evidence/target-07/retest-20261204/README.md).

Detailed results: [Operational evaluation](operations/evaluation-results.md).

### Consolidated Target 07 assessment

Both timing assessments are retained for traceability.
The approximate Discord notification delays and the
platform-recorded upper bounds are reported separately.

Trial 1 application-stop evidence was subsequently
verified, as recorded by the accountable owner.

Trials 1 and 2 are confirmed passes. Trial 3 remains
provisional in the consolidated assessment pending
reconciliation of its final UTC firing timestamp.

All recorded timings are below the 300-second threshold.
Application restoration was manually initiated.
Production monitoring and automated recovery remain
unverified.

Individual contribution attribution is preserved for
both Aissatou and Abdisalan.

## Target 08 - Live Idle Shutdown Retest, 4 December 2026

**Result: Live shutdown and recovery demonstration PASS.
Recurring nightly acceptance remains partially verified.**

Abdisalan and Aissatou conducted a coordinated operational
validation using the version-controlled Jenkins and Ansible
idle-shutdown implementation.

| Verification | Result |
|---|---|
| Jenkins Build 3 - Dry run | PASS |
| Automated idle-condition evaluation | PASS |
| Jenkins Build 4 - Live shutdown | PASS |
| Actual TEST VM power-off | PASS |
| VM startup and automatic container recovery | PASS |
| Application and Prometheus recovery | PASS |
| Persistent shutdown audit log | PASS |
| Recurring nightly trigger configuration | PASS |

The nightly Jenkins trigger is configured for 20:58
Europe/London, with dry-run mode enabled by default.

Three nightly dry-run executions and recurring live
shutdown activation remain outstanding.

All 24 screenshots and the evidence README passed
SHA-256 integrity verification.

Production remained isolated throughout the demonstration.

Evidence: [Target 08 December retest](evidence/target-08/retest-20261204/README.md).

Detailed results: [Operational evaluation](operations/evaluation-results.md).
