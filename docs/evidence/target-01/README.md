# Target 01 - Deployment Timing Evaluation

**Owner:** Yasin Mohammed Miah (Team Leader)
**Date:** 28 November 2026
**Environment:** TEST
**Result:** PASS (TEST scope)

## Acceptance criterion

Deploy a reviewed change to a healthy running
application in under 20 minutes.

## Measured results

| Measurement | Result |
|---|---|
| Pull request | #57 |
| Reviewer | AbdiAwil |
| Merge UTC | 23:09:24 |
| Jenkins build | 32 |
| Commit | c4da1e1 |
| Checkout UTC | 23:11:24.185 |
| GHCR publication UTC | 23:11:58.280 |
| TEST health verified UTC | 23:12:09.111 |
| TEST version verified UTC | 23:12:09.111 |
| Release logging UTC | 23:12:10.463 |
| Elapsed merge-to-TEST | 165.111 seconds |
| Required threshold | Under 1200 seconds |
| Result | PASS (TEST) |

## Technical validation

- 13 automated tests passed.
- Test coverage reached 97.09%.
- Gitleaks scanned 54 commits with no leaks detected.
- Bandit reported no issues.
- Trivy passed the configured security policy.
- GHCR publication succeeded.
- Ansible reported 14 OK and zero failed tasks.
- Application health and version checks passed.
- GitHub received the successful build status.

## Release image

ghcr.io/fiveops-bcu/support-app:c4da1e1

Digest:
sha256:a6a5c9e77da9516aef60becf6541fbf81a491da2b92b2a471a8748a53822a89f

## Evidence

- [Pull request 57](https://github.com/fiveops-bcu/fiveops/pull/57)
- [Jenkins Build 32](https://win-d52ppdakv0f.tailc7815e.ts.net/job/FiveOps-Pipeline/job/main/32/)
- [Console output](https://win-d52ppdakv0f.tailc7815e.ts.net/job/FiveOps-Pipeline/job/main/32/console)

## Limitations

This was a documentation-only release using cached
container build layers and existing TEST infrastructure.

Production deployment was intentionally disabled.
The measurement demonstrates TEST performance only.
GitHub merge time has second-level precision.
Independent endpoint responses and the raw release
log entry should be retained for complete traceability.

Trivy policy compliance does not establish that
the image is entirely vulnerability-free.
