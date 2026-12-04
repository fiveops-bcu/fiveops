# Contribution record: Fadumo Ibrahim (Quality and Security Engineer)

## Done, with evidence

### 16 November 2026 — Repository setup

- Enabled two-factor authentication and accessed the FiveOps repository.
- Cloned the repository, configured my Git identity and created the `contrib-fadumo` branch.

### 24–25 November 2026 — Security implementation and testing

- Reviewed the deployment playbook, security configuration and project evaluation requirements.
- Completed local Gitleaks repository scanning to check for exposed secrets.
- Installed and tested Bandit 1.9.4 against the application source code. The scan reported no security findings.
- Conducted controlled positive and negative Bandit tests to verify that HIGH-severity findings trigger a non-zero exit code.
- Completed local Trivy filesystem and misconfiguration scanning, including controlled failure testing.
- Generated JSON security reports for Bandit and Trivy.
- Implemented automated Gitleaks, Bandit and Trivy security stages in the Jenkinsfile, including failure thresholds and automatic JSON report archiving.
- Created [PR #26](https://github.com/fiveops-bcu/fiveops/pull/26), which was merged into main on 25 November 2026.
- Investigated Jenkins security branch build #1 and main build #10. Identified that Gitleaks was unavailable in the Jenkins execution environment.
- Confirmed that the pipeline stopped following the Gitleaks execution failure, preventing subsequent stages from running without security verification.
- Collaborated with Abdisalan to confirm installation of Gitleaks 8.30.1, Bandit 1.9.4 and Trivy 0.69.3 on the Jenkins server.
- Inspected Jenkins user accounts, authorization settings and credential inventory as part of the Target 04 access audit.
- Identified unrestricted permissions for authenticated Jenkins users as a least-privilege concern requiring further review.
- Identified a GitHub HTTP 403 commit-status error requiring investigation of token permissions.
- Coordinated with Arkadiusz regarding Task #16 security verification and outstanding integration requirements.

### 27 November 2026 — Integrated security validation

- Investigated Jenkins main build #18, which failed with exit code 2 during Trivy execution.
- Distinguished the Trivy execution failure from a vulnerability threshold failure.
- Identified a separate GitHub HTTP 403 commit-status error associated with personal access token permissions.
- Manually initiated Jenkins main build #19 to validate the integrated CI/CD pipeline.
- Confirmed that build #19 completed successfully in 58 seconds using commit `12e7093`.
- Verified successful execution of the Gitleaks security scan, automated Docker tests, Bandit security scan and Trivy container image scan.
- Confirmed that all 13 automated tests passed without failures.
- Verified that security scanning completed successfully before container image publication and TEST deployment.
- Confirmed automatic generation and archiving of security reports and build artifacts.

### Vulnerability remediation and residual risk

- Reviewed the Trivy container vulnerability results and verified remediation of the identified fixable vulnerabilities affecting `libzstd1` and `zlib1g`.
- Confirmed remediation of CVE-2026-124851 and CVE-2026-85091.
- Verified the updated package versions:
  - `libzstd1`: 1.5.7+dfsg-1+deb13u1
  - `zlib1g`: 1.3.dfsg+really1.3.1-1+deb13u1
- Confirmed that the final Trivy scan reported zero fixable HIGH-severity vulnerabilities and zero CRITICAL vulnerabilities.
- Identified 53 remaining unfixed HIGH-severity findings associated with 13 distinct CVEs.
- Recognised that the `--ignore-unfixed` configuration allows deployment when no applicable security fixes are available. These findings remain a residual security risk and require continued monitoring.
- Verified that passing the configured security gate does not mean that the container image is entirely vulnerability-free.

### Container publication and TEST deployment verification

- Verified successful publication of the container image to GitHub Container Registry (GHCR).
- Confirmed generation and archiving of the SHA-256 image digest, supporting image integrity and deployment traceability.
- Reviewed the GHCR authentication process, including disabled shell tracing and temporary Docker credential configuration.
- Identified Docker's temporary unencrypted credential storage warning as an area for further security review.
- Verified successful Ansible deployment to the TEST environment.
- Confirmed successful PostgreSQL and application configuration.
- Verified that the application health check completed successfully.
- Confirmed that the deployment recorded the last successful application version and deployment timestamp.
- Reviewed the Ansible execution summary: `ok=13`, `changed=5`, `unreachable=0`, `failed=0`.
- Confirmed that the Production Approval and Deploy to PROD stages were skipped. No production deployment was performed during build #19.

### Evidence

- [Security pipeline implementation — PR #26](https://github.com/fiveops-bcu/fiveops/pull/26)
- [FiveOps GitHub repository](https://github.com/fiveops-bcu/fiveops)
- Jenkins main build #18 — failure investigation.
- Jenkins main build #19 — successful integrated security validation and TEST deployment.
- Jenkins pipeline stage screenshots.
- Local positive and negative security testing records.
- Trivy vulnerability remediation and residual-risk evidence.
- Archived Jenkins build #19 artifacts:
  - `coverage.xml`
  - `bandit.json`
  - `gitleaks.json`
  - `trivy.json`
  - `image-digest.txt`

## In progress

- Task #16: Integrated security scanning successfully validated in Jenkins build #19. Final task documentation and formal closure remain to be confirmed.
- Complete the Target 04 access audit covering GitHub, Jenkins and virtual machine accounts.
- Investigate the GitHub HTTP 403 commit-status error with the team.
- Review Jenkins authorization settings against the principle of least privilege.
- Verify secure management of GHCR credentials and encrypted Ansible Vault configuration.
- Document residual container vulnerabilities and recommended monitoring arrangements.
- Consolidate security evidence for project evaluation and Viva 2.

## Next, towards Viva 2

- Complete the Target 04 access-control assessment.
- Confirm repository permissions, branch protection, individual accounts and two-factor authentication arrangements.
- Document the agreed scanner versions and vulnerability database information.
- Collect integrated negative-test evidence demonstrating that detected security violations prevent image publication and deployment.
- Review residual vulnerability management and future remediation requirements.
- Complete outstanding pull request reviews and provide constructive security feedback.
- Organise redacted screenshots, security reports and Jenkins build references.
- Prepare to explain and defend security gate implementation, vulnerability remediation, testing outcomes and remaining limitations during Viva 2.

## Current blockers

- GitHub repository administration settings require assistance from an authorised administrator.
- GitHub HTTP 403 commit-status error resolved on 28 November 2026.
- Jenkins least-privilege authorization requires further review.
- Target 04 cannot yet be recorded as fully passed.
- Local Gitleaks negative testing successfully validated on 29 November 2026; integrated Jenkins Gitleaks failure testing remains unverified.
- Remaining unfixed vulnerabilities require monitoring until suitable patches become available.

## My part in the web app

As Quality and Security Engineer, my responsibilities include verifying the security controls that protect the support-ticket application, its source code, dependencies, credentials and automated delivery pipeline.

My contribution includes implementing automated security gates, conducting controlled security tests, reviewing access controls, verifying vulnerability remediation and collecting evidence of successful security validation before application deployment.

The successful execution of Jenkins build #19 demonstrates that automated security scanning, application testing, container publication and TEST deployment can operate together within the integrated CI/CD pipeline. However, continued vulnerability monitoring, access-control improvements and further negative testing remain necessary to strengthen the overall security posture.

## 28 November 2026 — Security validation and remediation

### Bandit negative security test

- Created an isolated test branch, `test/security-bandit-negative`, to validate the automated Bandit security gate without introducing insecure code into main.
- Introduced a controlled Python security issue using `subprocess` with `shell=True`.
- Jenkins Build #2, executed on 27 November 2026, detected a HIGH-severity B602 issue associated with CWE-78.
- The security gate correctly failed the build and prevented Docker image creation.
- Application tests reported no failures, demonstrating that functional testing alone is insufficient to identify security weaknesses.
- Test commit: [110eaa2](https://github.com/fiveops-bcu/fiveops/commit/110eaa2).
- Result: PASS — expected security rejection demonstrated.

### Bandit remediation and recovery test

- Removed the temporary insecure Python file on 28 November 2026.
- Jenkins Build #3 completed successfully in 31 seconds with no application test failures.
- Security reports for Bandit, Gitleaks and Trivy were generated and archived.
- Cleanup commit: [d4676ae](https://github.com/fiveops-bcu/fiveops/commit/d4676ae).
- Preserved Jenkins Builds #2 and #3 using the permanent build retention option and added descriptions explaining their purpose and results.
- Result: PASS — successful pipeline recovery following remediation.

### Gitleaks negative security test

- Created a separate test branch, `test/security-gitleaks-negative`, to evaluate secret detection.
- Used synthetic test data only. No genuine credentials were introduced.
- Initial test commit: [db0639c](https://github.com/fiveops-bcu/fiveops/commit/db0639c).
- Updated test commit: [857a016](https://github.com/fiveops-bcu/fiveops/commit/857a016).
- Jenkins Builds #3 and #4 completed successfully rather than producing the expected security rejection.
- Result: INCONCLUSIVE — negative security gate behaviour was not demonstrated.
- Removed the temporary test file following validation.
- Neither security test branch is intended to be merged into main.

### Security validation summary

| Security control | Result |
| --- | --- |
| Bandit normal scan | Passed |
| Bandit negative test | Passed — build correctly blocked |
| Bandit recovery test | Passed |
| Gitleaks normal scan | Passed |
| Gitleaks negative test | Inconclusive |
| Trivy image security gate | Passed under the configured vulnerability policy |
| Integrated TEST deployment | Passed in main Build #19 |

### Critical evaluation and remaining recommendations

The Bandit negative and recovery tests demonstrate that automated security controls can prevent insecure code from progressing through the CI/CD pipeline and allow development to resume following remediation.

However, the Gitleaks negative test highlights a limitation in the current validation evidence. A successful scan does not guarantee that every possible secret format will be detected. Further investigation of detection rules, exclusions and test fixtures is recommended.

The remaining unfixed container vulnerabilities should continue to be monitored. Jenkins authorization, credential permissions and repository administration controls also require further verification before Target 04 can be recorded as fully satisfied.

Overall, the implemented security gates provide an additional layer of protection beyond functional testing. The results demonstrate practical security validation, remediation and recovery while recognising the limitations of automated scanning.

### Evidence retained

- Jenkins main Build #19 and archived security reports.
- Bandit negative Build #2 and recovery Build #3.
- GitHub test and remediation commits.
- Gitleaks negative test build results.
- GitHub contribution and pull request history.

All deliberately introduced security test files were removed from the current versions of their isolated test branches. Synthetic test data remains in Git history, and these branches must not be merged into main.




## 29 November 2026 - Final security validation

### Gitleaks negative test

A controlled negative test was completed using Gitleaks
v8.30.1 in an isolated local Git repository.

- Commits scanned: 1.
- Synthetic secrets detected: 1.
- Detection rule: github-pat.
- Secret value: REDACTED.
- Exit code: 1.
- Scan duration: 283 ms.
- Temporary repository successfully deleted.
- No synthetic credentials were pushed to GitHub.

The result confirms that Gitleaks detects a recognised
secret format and returns the failure status required
by the Jenkins security gate.

The earlier negative test was inconclusive because
the synthetic value did not match a recognised secret
format.

This validates local scanner behaviour using the
Jenkins scan flags, rather than a live Jenkins
deployment failure.

### GitHub status checks

The HTTP 403 commit-status issue was resolved on
28 November 2026 by Yasin. Branch protection now
requires continuous-integration/jenkins/pr-head.
PR #56 demonstrated that a failing test prevents merging.


### Trivy residual vulnerability evaluation

The reviewed Trivy report identified 53 HIGH-severity
findings across 13 distinct CVEs without available fixes.

The pipeline blocks fixable HIGH and CRITICAL
vulnerabilities. However, the --ignore-unfixed option
means vulnerabilities without available patches
remain a residual security risk.

Recommended actions include:

- Regular container image rescanning.
- Monitoring upstream security updates.
- Updating affected dependencies when fixes become available.
- Reviewing alternative base images where appropriate.

A successful security gate does not mean that the
container is completely free from vulnerabilities.


### Gitleaks evidence - 29 November 2026

- [Verified negative test](../evidence/security/SEC-gitleaks-negative-verified.png)
- [Safe test repository cleanup](../evidence/security/SEC-gitleaks-cleanup-verified.png)

## Individual Security Contribution – 1 December 2026

### Completed activities

- Resolved the merge conflict in PR #69 while preserving both the existing security audit and the team leader's updates.
- Successfully committed and pushed the conflict resolution (`531da9a`).
- Reviewed the Trivy vulnerability report from Jenkins main build #38.
- Identified 53 high-severity findings across 13 unique CVEs, with no critical vulnerabilities reported.
- Updated the Target 06 evidence document with scan results, residual risks and remediation recommendations.
- Confirmed TCP connectivity to the TEST VM through Tailscale on port 22.

### Access-control improvements

- Obtained approval from the team leader to implement Jenkins matrix-based security.
- Prepared individual permissions based on team responsibilities and the principle of least privilege.
- Identified the need to confirm administrator account ownership and configuration backup before applying changes.

### Outstanding activities

- Complete and verify Jenkins matrix-based security.
- Confirm SSH host identity and authorised VM login details.
- Verify VM user accounts and sudo permissions.
- Collect final access-control screenshots and update the Target 04 audit.

### Critical reflection

The vulnerability review demonstrates that successful automated security checks do not eliminate all security risks. Unpatched vulnerabilities require continued monitoring, while access-control changes must be carefully coordinated to prevent disruption to team members and deployment activities.

## Individual Security Contribution - 2 December 2026

### Completed activities

- Generated an individual ED25519 SSH key pair.
- Coordinated with the infrastructure administrator to establish an individual TEST VM account.
- Successfully authenticated using SSH.
- Verified username, hostname, user ID and group memberships.
- Performed a non-interactive sudo permissions check.
- Updated the Target 04 access-control audit.
- Preserved existing team documentation while adding Trivy vulnerability findings.
- Successfully committed and pushed security documentation.
- Confirmed that PR #69 was merged into main.
- Created a new branch for outstanding security updates.

### Critical reflection

Individual SSH authentication improves accountability by associating access with a named user rather than shared credentials. The sudo test demonstrated that passwordless sudo was unavailable, although administrator-side evidence is required to confirm effective permissions.

### Outstanding verification

Jenkins matrix-based permissions, GitHub token scope and the administrator's consolidated evidence pack require further verification.

### Administrator evidence integration – 2 December 2026

- Organised and uploaded nine administrator-provided security screenshots.
- Created an evidence index to improve traceability.
- Uploaded individual TEST VM SSH verification evidence.
- Linked supporting evidence to the Target 04 access-control audit.
- Preserved existing team documentation and audit findings.

Supporting evidence:

- [Administrator evidence index](../evidence/security/admin-verification/EVIDENCE_INDEX.md)
- [Individual SSH verification](../evidence/security/T04_Individual_SSH_Access_Verified.png)

Jenkins matrix-based permissions and GitHub token scope remain outstanding. These controls require further verification before Target 04 can be recorded as fully passed.
## Individual security contribution - 3 December 2026

Following the implementation of project-based matrix authorisation by Abdi, I independently tested Jenkins access controls against Target 04.

### Completed activities

- Verified authentication using my individual Jenkins account.
- Confirmed administrative access was denied because my account lacked Overall/Manage and Overall/Administer permissions.
- Tested unauthenticated access using an InPrivate browser session and confirmed redirection to the Jenkins login page.
- Collected and sanitised screenshots of both successful security tests.
- Reviewed the administrator-provided matrix implementation evidence.
- Updated the Target 04 security audit with verified findings and remaining limitations.

### Evidence

- [Restricted user access](../evidence/security/T04_04_Restricted_User_Access.png)
- [Anonymous access verification](../evidence/security/T04_05_Anonymous_Access_Disabled.png)
- [Updated Target 04 audit](../evidence/fadumo-target04-access-audit.md)

### Critical reflection

Independent verification demonstrated that the implemented access restrictions were effective for my auditing account. This reduces the risk of unauthorised administrative changes and supports accountability for Evolving Ltd.

Target 04 remains partially achieved because named administrator accountability, job-specific permissions, credential scopes and pipeline regression testing require further verification.

The implementation and independent testing demonstrate effective collaboration between the Platform Engineer and Quality and Security Engineer.

## Individual security contribution - 4 December 2026

### Final Target 04 evidence consolidation

- Consolidated administrator-provided matrix authorisation evidence with my independent Jenkins security tests.
- Updated the Target 04 access-control audit and acceptance criteria.
- Linked supporting evidence from merged PRs #74, #76 and #77.
- Documented successful restricted-user authentication and anonymous-access protection.
- Distinguished verified security controls from outstanding requirements.

### Supporting evidence

- [Updated Target 04 audit](../evidence/fadumo-target04-access-audit.md)
- [Administrator matrix evidence](../evidence/target-04/jenkins-matrix-20261203/EVIDENCE_INDEX.md)
- [PR #74](https://github.com/fiveops-bcu/fiveops/pull/74)
- [PR #76](https://github.com/fiveops-bcu/fiveops/pull/76)
- [PR #77](https://github.com/fiveops-bcu/fiveops/pull/77)

### Critical reflection

Combining administrator implementation evidence with independent security testing strengthens confidence in the access controls implemented for Evolving Ltd.

The evidence demonstrates effective collaboration between the Platform Engineer and Quality and Security Engineer.

Target 04 remains partially achieved because complete administrator accountability, credential scopes and effective job-specific permissions require further verification.
