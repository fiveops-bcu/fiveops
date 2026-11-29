## In progress

- Completing final CI/CD evidence collection and individual contribution documentation.
- Consolidating Jenkins pipeline evidence, security reports and Build #32 deployment timings.
- Completing the individual CI/CD evidence pull request and obtaining Team Leader review.
- Target 08 – Automated Idle Shutdown: Jenkins preparation job created and successfully tested. Actual VM shutdown and startup functionality is being handled separately by Abdisalan and remains subject to operational testing.

## Completed verification

- Successfully implemented and verified Jenkins CI/CD pipeline stages for Gitleaks, Docker/PostgreSQL tests, Bandit, Docker image builds and Trivy.
- Successfully executed all 13 automated tests with 97.09% code coverage.
- Verified Gitleaks scans with no secrets detected.
- Verified Bandit scans with no security issues identified.
- Successfully completed Trivy scans against the configured security policy.
- Successfully built Docker images tagged with Git commit SHAs.
- Successfully published authorised Docker images to GitHub Container Registry (GHCR).
- Verified GHCR authentication and image retrieval on the TEST environment.
- Successfully deployed GHCR-published images to TEST using Ansible.
- Verified application health and PostgreSQL availability after TEST deployment.
- Confirmed successful Ansible deployment with zero failed and unreachable tasks.
- Completed three controlled TEST rollback drills, all passing within 15, 15 and 14 seconds.
- Verified restoration of release `55b27ab`, its original immutable image reference and database availability.
- Achieved Evaluation Target 02.
- Confirmed successful restoration of GitHub commit-status reporting on 28 November 2026.
- Confirmed that the required Jenkins PR status check is active.
- Created the Jenkins `fiveops-idle` preparation pipeline for Target 08.
- Successfully executed `fiveops-idle` Build #1, which completed with `SUCCESS`.
- Verified that the preparation pipeline records the proposed TEST shutdown and startup schedules.
- Confirmed that `fiveops-idle` remains disabled and that no automatic build triggers are enabled.
- Confirmed that Build #1 performed no VM shutdown, startup or deployment operations.

## Next steps

1. Complete and organise the remaining individual CI/CD evidence.
2. Submit the individual evidence pull request for Team Leader review and obtain the required Jenkins check.
3. Provide Aissatou with the `fiveops-idle` Build #1 console output and configuration screenshots.
4. Coordinate with Abdisalan regarding the implementation and timing of Target 08 operational testing.
5. Record actual shutdown, recovery and health-check results only after authorised operational testing.
6. Continue production validation only when explicitly authorised by the infrastructure team.

## Blockers and dependencies

- Production deployment and runtime validation remain outstanding and require explicit authorisation.
- Production SSH key verification and production environment readiness have not been confirmed.
- Diagnostic Jenkins jobs remain disabled pending coordination with Abdisalan.
- Target 08 operational testing remains outstanding. Abdisalan has confirmed that he is working on the actual shutdown and startup functionality.
- The `fiveops-idle` Jenkins preparation job is intentionally disabled. It contains no active automatic shutdown or startup operations.
- Direct GHCR package access is not currently available to me; existing Jenkins publication evidence and recorded image digest are used instead.

## Latest Jenkins Evidence

**Build #32 – Successful pipeline execution**

- Jenkins build: `FiveOps-Pipeline/main/32`
- Branch: `main`
- Result: SUCCESS
- Commit: `c4da1e1`
- Gitleaks: 54 commits scanned, no leaks detected.
- Automated tests: 13 passed.
- Code coverage: 97.09%.
- PostgreSQL integration: passed.
- Bandit: no issues identified.
- Trivy: configured security policy passed.
- Docker image: `ghcr.io/fiveops-bcu/support-app:c4da1e1`
- GHCR digest: `sha256:a6a5c9e77da9516aef60becf6541fbf81a491da2b92b2a471a8748a53822a89f`
- GHCR publishing: successful.
- TEST deployment: successful.
- Application health and version verification: successful.
- Production approval and deployment: intentionally skipped.

**Build #32 – Deployment timing**

- GitHub merge: 23:09:24 UTC.
- Jenkins timestamped checkout: 23:11:24.185 UTC.
- GHCR publication: 23:11:58.280 UTC.
- TEST health and version verification: 23:12:09.111 UTC.
- Total merge-to-TEST verification: 165.111 seconds.
- These are intervals between recorded console events, not exact Jenkins stage execution durations.

**Quality-gate validation – PR #56**

- Baseline build: 13 tests passed.
- Controlled failure build: 13 passed and one intentional failure.
- Image publication and deployment were skipped following the failed test.
- Recovery build: 13 tests passed.
- PR #56 was closed without merging.
- The controlled experiment was conducted by the Team Leader; my contribution was the CI/CD implementation supporting the quality gates.

**GitHub commit-status reporting**

- The earlier HTTP 403 issue was resolved on 28 November 2026.
- The required Jenkins PR status check is now active.
- Historical HTTP 403 errors are retained as resolved incidents, not current blockers.

**Automated Rollback Evaluation**

- Three controlled TEST rollback drills completed successfully.
- Recorded durations: 15 seconds, 15 seconds and 14 seconds.
- Average duration: 14.67 seconds.
- Recovery release: `55b27ab`.
- Original immutable image reference and database availability verified.
- Evaluation Target 02: achieved.

**Target 08 – Jenkins Idle Management Preparation**

- Jenkins job: `fiveops-idle`
- Build: `#1`
- Result: SUCCESS
- Environment: TEST
- Timezone: Europe/London
- Proposed shutdown schedule: Monday–Friday at 20:00.
- Proposed startup schedule: Tuesday–Saturday at 08:00.
- Shutdown cron proposal: `0 20 * * 1-5`
- Startup cron proposal: `0 8 * * 2-6`
- Job status: Disabled.
- Automatic build triggers: Disabled.
- Execution authorised variable: `false`.
- No VM shutdown, startup or deployment was performed during Build #1.
- Abdisalan confirmed permission to proceed and advised that he is working on the actual Target 08 functionality.
- Operational testing and VM recovery evidence remain outstanding.

**Earlier Jenkins verification**

- Build #19 successfully completed the CI/CD pipeline, GHCR publishing and TEST deployment.
- Build #24 successfully completed the pipeline, automated tests, security scans, GHCR publication and TEST deployment.
- Build #18 previously encountered a Trivy runtime SIGBUS error. Subsequent successful scans demonstrated that this earlier failure was no longer blocking the pipeline.

## Validation status

The automated CI pipeline, security scanning, GHCR publishing, TEST deployment, quality-gate behaviour and automated rollback evaluation have been demonstrated successfully.

Target 08 preparation has also been completed and its Jenkins pipeline tested. Actual VM shutdown and startup functionality has not yet been operationally verified.

Production deployment, fresh infrastructure rebuild and complete release-wide compliance remain unverified.
