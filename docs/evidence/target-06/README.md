# Target 06 - Automated Quality Gate Validation

**Owner:** Yasin Mohammed Miah (Team Leader)
**Date:** 28 November 2026
**Validation PR:** #56
**Environment:** Jenkins CI/CD and GitHub

## Objective

Demonstrate that automated application testing prevents
defective changes from progressing through the delivery
pipeline and that GitHub requires successful Jenkins
validation before merging.

## Configuration changes

- Created a repository-restricted GitHub token.
- Configured commit-status read and write permissions.
- Configured the fiveops-github-ci Jenkins credential.
- Resolved the observed GitHub HTTP 403 reporting issue.
- Corrected the Jenkins HTTPS root URL.
- Configured the mandatory Jenkins PR status check.
- Verified that protect-main is active with no bypass actors.

Required status check:
continuous-integration/jenkins/pr-head

## Main pipeline verification

Jenkins main Build #31 successfully completed in 39 seconds.

- Source revision: 9897e5f
- Automated testing and security scanning passed.
- Docker image publication succeeded.
- TEST deployment succeeded.
- Production deployment was intentionally disabled.

## Controlled quality-gate experiments

| Build | Experiment | Passed | Failed | Outcome |
|---|---|---:|---:|---|
| 1 | Baseline | 13 | 0 | SUCCESS |
| 2 | Intentional application-test failure | 13 | 1 | Expected FAILURE |
| 3 | Recovery following test removal | 13 | 0 | SUCCESS |

## Negative test results

Build #2 used commit 3478f35 and completed in 20 seconds.

The application testing stage failed as intended.
Subsequent security scanning, image building, image
publication and deployment stages were skipped.

GitHub received the failed required Jenkins status.

## Recovery

The intentional failing test was removed.
Build #3 successfully completed with no failed tests.

PR #56 was closed without merging.

## Evidence

- [Validation PR #56](https://github.com/fiveops-bcu/fiveops/pull/56)
- [Main Build 31](https://win-d52ppdakv0f.tailc7815e.ts.net/job/FiveOps-Pipeline/job/main/31/)
- [Baseline Build 1](https://win-d52ppdakv0f.tailc7815e.ts.net/job/FiveOps-Pipeline/job/PR-56/1/)
- [Negative Build 2](https://win-d52ppdakv0f.tailc7815e.ts.net/job/FiveOps-Pipeline/job/PR-56/2/)
- [Recovery Build 3](https://win-d52ppdakv0f.tailc7815e.ts.net/job/FiveOps-Pipeline/job/PR-56/3/)

Screenshots are retained in the validation PR.

## Evaluation and limitations

The controlled application quality-gate experiment passed.

The GitHub status check was mandatory and failed as
expected. Reviewer approval was also outstanding, so
Jenkins was not isolated as the sole merge blocker.

Full release-wide compliance requires further assessment.
Production runtime validation remains outstanding.
The wider Target 04 access-control audit is not complete.

## Additional Security Validation – Trivy Review

**Contributor:** Fadumo Ibrahim – Quality and Security Engineer

**Review date:** 1 December 2026

**Evidence:** Jenkins main build #38 (29 November 2026), `trivy.json`

### Scan results

- Critical vulnerabilities: 0

- High-severity package-level findings: 53

- Unique CVEs: 13

- Affected findings: 46

- Fix deferred: 7

- Fixed versions listed: 0

- Python dependency vulnerabilities reported: 0

### Security evaluation

Although build #38 completed successfully, the remaining vulnerabilities demonstrate that a successful pipeline does not guarantee a vulnerability-free container.

The container runs under the non-root account `appuser`, reducing privilege-related security risks. However, regular vulnerability scanning, base-image updates and documented risk assessments remain necessary.

### Limitations and recommendations

Build #38 was the last successful main build available for review. These findings do not establish the vulnerability status of subsequent builds.

Container vulnerability scanning has been verified for build #38, but residual vulnerabilities require continued monitoring and remediation when suitable patches become available.
