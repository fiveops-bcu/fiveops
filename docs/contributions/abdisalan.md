# Abdisalan Mohamed - Platform Engineer Contribution Record
# Record TEST deployment and monitoring handoff and the description Related to #18.

Project: FiveOps — DevOps and Enterprise Automation
Progress date: 22 November 2026

## 1. Completed Tasks

- Installed and configured Jenkins on the BCU Ubuntu VMware VM.
- Verified that Jenkins is running successfully.
- Configured Docker access for the Jenkins service account.
- Enabled and tested SSH connectivity.
- Verified connectivity between Windows and Ubuntu.
- Configured Windows port forwarding for Jenkins.
- Configured private HTTPS access using Tailscale Serve.
- Successfully tested the Jenkins HTTPS endpoint.
- Set up remote access for Arkadiusz and Yasin.

## 2. GitHub Contributions

- PR #5: Vagrant infrastructure configuration (merged).
- Compared existing Ansible playbooks with merged PR #9.

## 3. Work in Progress

- Fadumo's remote Jenkins access.
- GHCR integration and permissions.
- Ansible deploy.yml configuration.
- Test and production deployment.
- Automatic rollback and recovery testing.
- Infrastructure idempotency testing.

## 4. Technical Limitations

Jenkins currently runs on the BCU Ubuntu VMware VM.
The planned four-VM infrastructure has not yet been
verified.

Remote access depends on the Windows host, VMware
guest and Tailscale services remaining operational.

## 5. Next Actions

1. Give Fadumo access to Jenkins.
2. Coordinate security credentials with Fadumo.
3. Support Arkadiusz's Jenkins pipeline integration.
4. Implement and test Ansible deployment.
5. Collect screenshots, logs and evaluation evidence.
## Progress Update — 24 November 2026

### Completed Infrastructure Work

- Created and started the FiveOps Ubuntu 24.04 test VM using Vagrant and VMware Workstation.
- Confirmed connectivity between the Jenkins server (`192.168.174.128`) and test server (`192.168.174.129`).
- Created the `deploy` account and configured secure SSH public-key authentication.
- Verified Ansible connectivity using the ping module.
- Verified Ansible administrator access to the test server.
- Installed Docker and Docker Compose using Ansible.
- Executed `common.yml` successfully against the test environment.
- Verified Docker access without sudo for the deployment account.
- Completed an Ansible idempotency test with **6 successful tasks, 0 changes, 0 failures and 0 unreachable hosts**.
- Downloaded the latest FiveOps application source separately to overcome Git fetch timeouts.

### Work Remaining

- Develop and test the Ansible `deploy.yml` playbook.
- Deploy the Flask application and PostgreSQL database to the test VM.
- Verify the application `/health` endpoint.
- Integrate deployments with Jenkins and GHCR.
- Create and configure the production VM.
- Implement production approval, rollback and recovery testing.
- Collect screenshots and deployment evidence.

### Current Progress

Estimated Platform Engineer progress: approximately 60%.

The infrastructure for the test environment is working. Application deployment, production configuration and pipeline integration remain incomplete.

### Next Milestone

Deploy the FiveOps application to the test environment and verify a successful health-check response.

## Progress Update — 25 November 2026

### Completed and Verified

- Deployed the FiveOps Flask application and PostgreSQL to the VMware test VM using Ansible.
- Verified application health with HTTP 200 and {"status":"ok"}.
- Configured Jenkins SSH, sudo and Ansible Vault credentials.
- Successfully tested Jenkins-triggered Ansible deployment.
- Configured the GHCR publishing credential `ghcr-push` in Jenkins.
- Verified Gitleaks 8.30.1 runs under the Jenkins service account.
- Created PR #31 for Jenkins image transfer and Ansible integration.
- Created PR #33 for draft automatic rollback functionality.
- Added Ansible block/rescue recovery logic and release logging.
- Passed Ansible syntax and Git formatting checks.
- Verified the previous Docker image is available on the test VM.
- Created and verified the root-protected Compose recovery backup.
- Created a PostgreSQL backup and verified its archive catalogue.
- Configured Tailscale on the test VM and created an individual Linux account for the Operations Engineer.

### Outstanding Work

- Complete and measure a controlled automatic rollback test.
- Integrate GHCR image publishing and deployment with Arkadiusz.
- Provision production and monitoring VMs when resources permit.
- Complete infrastructure rebuild evidence and deployment measurements.
- Obtain reviews and approval for PR #31 and PR #33.

### Pull Requests

- PR #25: Ansible test deployment (merged).
- PR #31: Jenkins–Ansible integration (open).
- PR #33: Automatic rollback implementation (open; testing pending).

No successful automatic rollback or full production deployment is claimed at this stage.

## Platform Engineering Progress - 27 November 2026

### 1. TEST Infrastructure and GHCR Deployment

Verified the operational VMware TEST environment,
Jenkins and Ansible deployment integration, PostgreSQL
persistent storage and application health.

- TEST server: fiveops-test
- TEST IP: 192.168.174.129
- Previous healthy release: b219a76
- Latest verified release: 12e7093
- PostgreSQL version: 17
- Persistent database volume: fiveops_pgdata

Verified release records:

```text
2026-11-26T20:35:59Z DEPLOY b219a76 SUCCESS
2026-11-27T17:51:46Z DEPLOY 12e7093 SUCCESS
```

Both GHCR images and their respective Compose
configurations were available for recovery testing.

### 2. Secure Production Deployment Integration

Implemented the production integration changes in:

- Branch: platform/production-integration
- Commit: bfd1775

Implementation includes:

- Shared Ansible deployment logic.
- Immutable container image digest support.
- Separate production credential references.
- Restricted production approval.
- Application health and version validation.
- Automatic rollback logic.
- Production inventory safety validation.

Ansible syntax and Jenkinsfile validation passed.

A negative safety test correctly rejected an empty
production inventory.

Live production deployment remains unverified due
to host memory limitations. Production must remain
disabled until configuration, review and runtime
validation are completed.

### 3. PostgreSQL Backup and Recovery

Created and validated a fresh PostgreSQL backup.

Performed logical database restoration into separate
temporary databases without overwriting the live
FiveOps database.

Populated recovery test results:

```text
RESTORATION SUCCESSFUL
Recovery duration: 874 milliseconds
```

- Two fictional customer records recovered.
- Three fictional support tickets recovered.
- Customer-ticket relationships preserved.
- Database constraints restored.
- Live database record counts remained unchanged.
- Both temporary recovery databases removed.

SHA-256 integrity verification:

```text
TABLE: customer
DATA INTEGRITY: PASS

TABLE: ticket
DATA INTEGRITY: PASS

ALL TABLE DATA INTEGRITY CHECKS PASSED
```

The measured result demonstrates logical recovery
of a small synthetic dataset within the existing
PostgreSQL instance, not full server disaster recovery.

### 4. Ansible Configuration Drift Investigation

Identified an outdated TEST inventory address and
resolved connectivity using an environment-specific
inventory override.

Original Ansible check-mode result:

```text
test : ok=6 changed=1 unreachable=0 failed=0
```

The predicted change concerned the Jenkins deployment
public key.

Compared the repository key, authorised TEST key
and active Jenkins credential fingerprints.

A temporary Jenkins diagnostic pipeline confirmed
that the active Jenkins SSH credential matched
the currently authorised TEST deployment key.

No private keys were exposed or changed.

### 5. Environment-Specific Deployment Configuration

Implemented the deploy_public_key_file variable
to support environment-specific public-key selection.

- Branch: platform/environment-specific-deploy-key
- Commit: 37a6207

Updated README.md with configuration instructions
and validation evidence.

The legacy public-key fallback remains for backwards
compatibility and must be verified before use.

### 6. Infrastructure Idempotency

Corrected Ansible check-mode result:

```text
test : ok=6 changed=0 unreachable=0 failed=0
```

First actual provisioning run:

```text
Fri Nov 27 07:27:50 PM UTC 2026
test : ok=6 changed=0 unreachable=0 failed=0
```

Second actual provisioning run:

```text
Fri Nov 27 07:28:57 PM UTC 2026
test : ok=6 changed=0 unreachable=0 failed=0
```

Final application verification:

```text
Fri Nov 27 07:29:26 PM UTC 2026
{"status":"ok"}
{"version":"12e7093"}
```

Both actual provisioning executions demonstrated
idempotency on the existing TEST virtual machine.

A fresh VM rebuild remains outstanding.

### 7. Team Collaboration

Coordinated with Arkadiusz regarding Jenkins
deployment credentials, release verification
and controlled recovery testing.

Coordinated with Aissatou regarding Prometheus,
Grafana, Alertmanager and planned alert tests.

Monitoring readiness was reported by Aissatou.
Formal alert notification and application rollback
timing tests remain outstanding.

### 8. Evaluation Status

- Target 01: Deployment timing evidence pending.
- Target 02: Database recovery verified; three
  timed application rollback drills pending.
- Target 03: Two identifiable GHCR releases verified.
- Target 04: Deployment credential verification
  completed; wider access audit pending.
- Target 05: Ansible idempotency demonstrated;
  fresh VM rebuild pending.
- Target 06: CI/CD testing evidence requires
  confirmation from the responsible engineer.
- Target 07: Three alert notification tests pending.
- Target 08: Automated idle shutdown verification
  pending.

### 9. Outstanding Platform Engineering Work

- Complete coordinated application rollback drills.
- Support coordinated alert notification testing.
- Complete fresh VM rebuild verification.
- Complete production runtime validation when
  sufficient infrastructure resources are available.
- Resolve remaining inventory portability issues.
- Obtain peer review of submitted technical changes.
- Prepare demonstration and Viva 2 evidence.

## Final Evaluation Update - 27 November 2026

This update supersedes outstanding statuses recorded
in the earlier progress entries above.

### 1. Production Deployment Integration

- PR #46 merged.
- Shared automatic rollback mechanism integrated.
- Immutable image deployment supported.
- Production runtime validation remains outstanding.

### 2. Security Improvement Through Peer Review

Following Arkadiusz's review, the implicit legacy
SSH public-key fallback was removed.

Explicit public-key selection is now mandatory.

- Remediation commit: d9ed450
- PR #48 merged.
- Merge commit: e161fcd
- Negative security test: passed.
- Positive validation: passed.

Two actual provisioning runs completed successfully:

```text
20:50:52 UTC
test : ok=10 changed=0 unreachable=0 failed=0

20:51:14 UTC
test : ok=10 changed=0 unreachable=0 failed=0
```

The approved TEST deployment public key was verified
against the active Jenkins SSH credential.

Production key verification remains outstanding.

### 3. Individual Contribution Documentation

- PR #49 merged.
- Merge commit: 55b27ab

### 4. Automated Application Rollback Evaluation

Implemented and executed three controlled TEST
rollback drills using the original Ansible rescue
mechanism and immutable GHCR images.

Diagnostic Jenkins job:
FiveOps-TEST-Rollback-Drill

| Build | Duration | Result |
|---|---:|---|
| #1 | 15 seconds | PASS |
| #2 | 15 seconds | PASS |
| #3 | 14 seconds | PASS |

- Average duration: 14.67 seconds.
- Slowest duration: 15 seconds.
- Successful recovery: 3/3.
- Evaluation Target 02: PASS.

All three tests restored the original application
release, 55b27ab, and verified its immutable image
reference, application health and database readiness.

Independent TEST verification:

```text
2026-11-27 21:38:59 UTC
{"status":"ok"}
{"version":"55b27ab"}
/var/run/postgresql:5432 - accepting connections
```

The results demonstrate controlled application
recovery on existing TEST infrastructure.

### 5. Remaining Evaluation Work

- Target 01: Obtain deployment timing evidence.
- Target 02: Completed.
- Target 03: Confirm Jenkins build-to-digest linkage.
- Target 04: Complete wider access-control verification.
- Target 05: Idempotency passed; fresh rebuild pending.
- Target 06: Confirm CI/CD quality-gate evidence.
- Target 07: Complete coordinated alert notification tests.
- Target 08: Confirm automated idle shutdown.

Production runtime validation remains outstanding
because of infrastructure resource limitations.

Further details are documented in
docs/operations/rollback.md.

## Final Infrastructure Evaluation - 29 November 2026

### Target 05 - Infrastructure Reproducibility

- TEST Vagrant configuration validated successfully.
- Monitoring Vagrant configuration validated successfully.
- Three VMware servers confirmed running.
- All three servers connected to Tailscale.
- Dedicated Jenkins Tailscale connection configured.
- TEST application and PostgreSQL health verified.
- Grafana, Prometheus and Loki readiness verified.
- Windows automatic sleep and hibernation disabled
  while connected to mains power.

Two previously recorded Ansible provisioning runs
returned:

test : ok=10 changed=0 unreachable=0 failed=0

### Evaluation Limitations

The host has 15.71 GB RAM, with only 0.58 GB
available during the assessment.

A fresh VM rebuild was deferred to protect the
operational infrastructure and avoid interrupting
team activities.

Original standalone Ansible execution logs were
not located.

Target 05 remains PARTIAL. Full infrastructure
reproducibility and production runtime validation
remain outstanding.

See [Target 05 evidence](../evidence/target-05/README.md).


## Platform Engineer evidence update - 2 December 2026
Validated operational TEST and Monitoring Vagrantfiles on Windows and confirmed three running VMware VMs. Executed version-controlled common.yml from commit 502cfe6 against TEST twice: both ok=10 changed=0 unreachable=0 failed=0. Verified Docker, SSH, PostgreSQL and Alloy, application health OK and version af5a5c4. Fresh isolated VM rebuild and fresh service recovery deferred: only 0.54 GB of 15.71 GB host RAM free. Target 05 partial.
Supported Fadumo with global Jenkins config backup, idle executor verification, admin identity, SSH fingerprint, account/group/sudo and effective SSH settings. Her individual account, actual token scopes and post-matrix administrator access remain unverified. Supported Arkadiusz by adding missing TEST Vault variables, validating names and lengths, and restoring offline TEST and Monitoring VMs. Build #46 showed a success icon; full build log/digest evidence not independently confirmed here. Credential rotation remains outstanding.
Target 02 documented restoration: 874 ms, two synthetic customers and three tickets, matching integrity checks; original screenshots not located. Target 08 accelerated shutdown/startup completed; nightly recurrence unverified. No production deployment or fresh rebuild claimed.

## Target 04 — Jenkins matrix authorisation and TEST access — 3 December 2026

- Completed individual TEST account configuration for Fadumo on 2 December: UID 1003, SSH directory mode 700, authorized_keys mode 600, locked password, no sudo or Docker group privileges and matching ED25519 public-key fingerprint. Server-side configuration was documented in commit `71319aa`; Fadumo subsequently reported successful independent SSH authentication in PR #73.
- Audited Jenkins on BCUVMware and identified the previous unrestricted authenticated-user authorisation. Confirmed Matrix Authorization plugin files and created a root-owned, mode-600 global configuration backup with byte comparison PASS.
- Configured project-based matrix authorisation: `admin` has Overall/Administer; `aissatou`, `arkadiusz`, `fadumo` and `yasin` have explicit global Overall/Read, Job/Read and View/Read. No global grants for Anonymous or Authenticated Users. Applied configuration and accessed Security in a separate private browser session.
- At 11:12:55 UTC on 3 December, verified the persisted `ProjectMatrixAuthorizationStrategy` and active Jenkins service.
- Global matrix implementation and administrator-side verification: PASS. Independent restricted-user access checks, effective job-specific permissions, pipeline regression, broader VM access and credential-scope/rotation checks remain outstanding. No claim of comprehensive least privilege or full Target 04 acceptance.

Evidence: [Target 04 matrix implementation and verification](../evidence/target-04/jenkins-matrix-20261203/EVIDENCE_INDEX.md).

## Target 04 - Monitoring VM Least-Privilege Remediation - 3 December 2026

### Changes implemented

- Audited individual monitoring VM accounts and effective privileges.
- Identified root-equivalent access through Docker group membership.
- Configured restricted container-listing permissions for Aissatou.
- Removed Aissatou from the unrestricted Docker group.
- Verified that direct Docker access was denied.
- Verified that authorised container listing remained functional.
- Confirmed all six monitoring containers remained running.
- Confirmed no remaining processes under Aissatou's account.
- Verified SSH key permissions and locked account password.

### Evaluation

Monitoring Docker privilege remediation: PASS.

Platform-side access-control remediation has been completed and verified within the tested scope.

Full Target 04 acceptance remains subject to outstanding team-level security verification, independent operational access confirmation and residual SSH security risks.

### Supporting evidence

- T04_39_Monitoring_VM_Account_Privilege_Audit.png
- T04_40_Monitoring_VM_SSH_Security_Verification.png
- T04_41_Monitoring_Restricted_Docker_Access.png
- T04_42_Monitoring_Least_Privilege_Verification.png
- T04_43_Monitoring_Remaining_Session_Verification.png

## Target 07 - Controlled Alert Retest, 4 December 2026

Role: Platform Engineer

In collaboration with Aissatou, I repeated the controlled
application failure trials to strengthen the Target 07 evidence.

My individual contributions:
- Safely suspended PROD to release host resources.
- Restored TEST and Monitoring VM availability.
- Verified all nine application and monitoring containers.
- Confirmed application health and deployed version 64a5128.
- Verified Prometheus scrape targets and application probes.
- Executed three controlled TEST application failures.
- Recorded precise UTC failure and restart timestamps.
- Restored the application following each trial.
- Verified final application health and alert clearance.
- Prepared 28 screenshots and verified their SHA-256 checksums.

Aissatou independently verified monitoring behaviour,
Discord firing notifications and alert resolution.

Results:
- Trial 1: 101.825 seconds upper bound - PASS.
- Trial 2: 120.578 seconds upper bound - PASS.
- Trial 3: 117.740 seconds upper bound - Provisional PASS.

All observed notification times were below 300 seconds.
Trial 3 remains subject to final firing timestamp UTC confirmation.

Production remained isolated throughout testing.

Evidence: [Target 07 December retest](../evidence/target-07/retest-20261204/README.md).

## Target 08 - Automated Idle Shutdown Retest, 4 December 2026

Role: Platform Engineer

In collaboration with Aissatou, I completed the live
automated idle-shutdown and recovery demonstration.

My individual contributions:
- Audited existing Windows scheduled tasks and triggers.
- Reconfigured Jenkins to use the version-controlled pipeline.
- Troubleshot the initial DRY_RUN parameter error.
- Successfully executed Jenkins dry-run Build 3.
- Verified automated idle-condition evaluation.
- Successfully executed live shutdown Build 4.
- Confirmed actual TEST VM power-off.
- Restored TEST using Vagrant.
- Verified automatic application, database and Alloy recovery.
- Verified application health and Prometheus recovery.
- Confirmed persistent shutdown audit records.
- Verified the nightly Jenkins trigger at 20:58 UK time.
- Consolidated 24 screenshots and verified evidence integrity.

Aissatou independently verified operational monitoring,
service interruption and recovery.

The live shutdown and recovery demonstration passed.
Recurring nightly execution and live schedule activation
remain outstanding.

Production remained isolated throughout testing.

Evidence: [Target 08 December retest](../evidence/target-08/retest-20261204/README.md).

## Final Production Integration - 4 December 2026

As Platform Engineer, I completed:

- Production VM provisioning using Vagrant and VMware.
- Ansible baseline configuration and idempotency verification.
- Production SSH hardening and dedicated deployment access.
- Production inventory and encrypted Ansible Vault.
- Read-only GHCR authentication verification.
- Dedicated Jenkins production folder and access matrix.
- Production infrastructure security and resource assessment.
- Dedicated trusted production pipeline implementation.
- Successful Jenkinsfile syntax validation.
- Default deployment safety gate verification in Build 5.
- Mandatory production safety lock verification in Build 6.
- Production evidence consolidation and integrity verification.

## Final engineering decision

Production deployment remains locked because the shared
Jenkins controller has root-equivalent Docker privileges
and available host memory limits isolated infrastructure.

This decision preserves TEST availability, monitoring
and production credential security.

Production infrastructure and pipeline preparation are
partially complete. Live deployment, trusted execution,
credential integration and production rollback remain
unverified.

Evidence: [Production final evidence](../evidence/production/production-final-20261204/README.md).

Related PRs: #80, #82 and #83.
