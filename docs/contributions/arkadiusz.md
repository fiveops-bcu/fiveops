# Contribution record: Arkadiusz Borkowski (CI/CD Engineer)

## Role and responsibilities

As the CI/CD Engineer for the FiveOps project, my responsibility was to help implement and validate the automated delivery workflow for the Evolving Ltd support-ticket application.

My work focused on Docker configuration, Jenkins pipeline implementation and integration, automated testing stages, container image creation and publication, TEST deployment support, pipeline troubleshooting and individual evidence documentation.

The project involved collaboration across several roles:

- Yasin Mohammed Miah – Team Leader, application development, project coordination and controlled quality-gate experiment.
- Abdisalan Mohamed – Platform Engineer, Jenkins and infrastructure configuration, including Ansible and TEST environment configuration.
- Fadumo Ibrahim – Quality and Security Engineer, security validation and access-control work.
- Aissatou Diallo – Operations and Monitoring Engineer, monitoring and operational sustainability.
- Arkadiusz Borkowski – CI/CD Engineer, Docker configuration, Jenkins pipeline integration, automated delivery and supporting evidence.

My individual contribution should be distinguished from shared team results and work owned by other team members.

## 1. Repository setup and contribution management

- Accessed the shared FiveOps GitHub repository and reviewed the project structure and contribution requirements.
- Worked through individual branches and pull requests rather than making direct changes to the protected main branch.
- Created and maintained my individual contribution record at `docs/contributions/arkadiusz.md`.
- Used pull requests to document changes and provide a reviewable history of my work.
- Contributed to the CI/CD implementation and its supporting documentation.

Repository: https://github.com/fiveops-bcu/fiveops

## 2. Docker installation and application containerisation

- Installed Docker Desktop on my Windows development environment.
- Configured Windows Subsystem for Linux (WSL) and Ubuntu after the initial Docker installation identified the missing WSL requirement.
- Verified the Docker installation using `docker run --rm hello-world`.
- Added and worked on the Docker configuration files:
  - `Dockerfile`
  - `.dockerignore`
  - `docker-compose.test.yml`
- Configured the application container using Python 3.12 Slim, application dependencies, the Flask application and Gunicorn.
- Configured the application container to run as a non-root user.
- Built the local image using `docker build -t support-app:local .`.
- Checked the application health and version endpoints during local validation.

The purpose of this work was to package the application and its dependencies into a consistent container environment that could be used by the automated pipeline.

## 3. Jenkins CI/CD pipeline implementation and integration

My CI/CD work focused on integrating the automated delivery stages into the FiveOps Jenkins pipeline.

The pipeline covered the following activities:

1. Source-code checkout from Git.
2. Gitleaks secret scanning.
3. Docker-based application and PostgreSQL testing.
4. Bandit security scanning.
5. Docker image construction.
6. Trivy container image scanning.
7. Image publication to GitHub Container Registry (GHCR).
8. Ansible-based deployment to the TEST environment.
9. Application health and version verification.

I worked on the Jenkins pipeline configuration and integration of the delivery stages. The Jenkins server and infrastructure configuration involved collaboration with the Platform Engineer and other team members.

The pipeline was designed to prevent failed tests or configured security-gate failures from progressing to image publication and deployment.

## 4. Jenkins Build #32 – successful CI/CD and TEST validation

Build #32 provided evidence of a successful integrated pipeline execution.

Recorded results:

- Source commit: `c4da1e1`.
- Automated tests: 13/13 passed.
- Code coverage: 97.09%, exceeding the 80% threshold.
- PostgreSQL integration tests: passed.
- Gitleaks: no secrets detected in the recorded scan.
- Bandit: configured security checks passed.
- Trivy: configured security policy passed.
- Docker image: successfully built and published to GHCR.
- TEST deployment: completed successfully.
- Application health and version checks: passed.

Published image:

`ghcr.io/fiveops-bcu/support-app:c4da1e1`

Recorded SHA-256 digest:

`a6a5c9e77da9516aef60becf6541fbf81a491da2b92b2a471a8748a53822a89f`

The recorded merge-to-healthy-TEST time was approximately 165.111 seconds.

This timing is evidence for this particular execution. It should not be presented as a production deployment time or as a median across five or more builds.

## 5. Jenkins Build #42 – TEST deployment failure investigation

**Pipeline:** FiveOps-Pipeline  
**Branch:** main  
**Build:** #42  
**Result:** FAILURE

I investigated the failed Jenkins main pipeline Build #42 to identify the cause of the deployment failure and distinguish it from failures in the earlier CI stages.

The pipeline successfully completed:

- Automated tests: 98 passed.
- Code coverage: 99.08%.
- Gitleaks, Bandit and Trivy security checks under the configured policies.
- Docker image build.
- GHCR image publication.

The failure occurred during the Ansible TEST deployment stage, at:

`Validate login secrets from the environment vault`

The investigation identified two missing required application secrets in the TEST Ansible Vault:

- `app_secret_key` – minimum 32 characters.
- `app_admin_password` – minimum 8 characters.

I identified the missing configuration requirements and escalated the issue to Abdisalan for secure verification and correction of the TEST Vault.

No secret values were exposed or committed to GitHub.

Build #42 demonstrated that the CI stages could complete successfully while deployment validation correctly blocked an environment with incomplete configuration.

The infrastructure correction was handled separately from my CI/CD investigation. The subsequent successful Build #46 provided evidence of successful TEST deployment.

## 6. Jenkins Build #46 – successful recovery and TEST deployment

Build #46 completed successfully on 2 December 2026.

Recorded results:

- Source revision: `af5a5c48599a7dc73b83b7fc49dcd2feb207e449`.
- Automated tests: 98/98 passed.
- Code coverage: 99.08%, exceeding the 80% threshold.
- Gitleaks: zero findings.
- Bandit and Trivy: configured security policies passed.
- Docker image successfully published to GHCR.
- Ansible execution: 16 tasks OK, 4 changed, 0 failed and 0 unreachable.
- TEST application health, version and authenticated ticket checks passed.

Published image tag:

`af5a5c4`

Recorded image digest:

`1650174f680c38391bea886fb16acf7c00140e7e26fb48c3844297aa70d1ef70`

This build provided evidence that the integrated pipeline and TEST deployment could complete successfully after the earlier Vault configuration issue was addressed.

Production deployment was not performed. Production approval and deployment stages remained outside this validation.

## 7. Pull requests and individual contribution history

My contribution and documentation history includes the following pull requests:

- [PR #62](https://github.com/fiveops-bcu/fiveops/pull/62) – individual contribution and CI/CD evidence documentation.
- [PR #66](https://github.com/fiveops-bcu/fiveops/pull/66) – supporting contribution and evidence documentation.
- [PR #71](https://github.com/fiveops-bcu/fiveops/pull/71) – Jenkins Build #42 failure investigation documentation.

These pull requests provide a reviewable record of my documentation and contribution history. The exact implementation scope of each pull request should be understood from its changed files and commits.

## 8. Quality-gate validation and team collaboration

The team demonstrated the behaviour of the automated quality gate through the controlled experiment in PR #56.

The experiment was conducted by the Team Leader, Yasin. It demonstrated a successful baseline, an intentional application test failure and a subsequent recovery.

The failed test prevented downstream image publication and deployment.

My contribution was to work on the CI/CD pipeline integration that supports automated validation and controlled progression through the delivery stages. I do not claim ownership of Yasin's controlled experiment.

The team also resolved the GitHub HTTP 403 commit-status reporting issue on 28 November 2026. The required Jenkins pull-request status check was subsequently active.

## 9. Project targets related to my role

### Target 01 – Deployment under 20 minutes

This was a shared target involving CI/CD and team coordination.

Build #32 recorded approximately 165.111 seconds from merge to a healthy TEST deployment.

This is useful evidence for the measured execution, but it does not establish a median across at least five builds or demonstrate production deployment.

### Target 03 – Deployment traceability

My CI/CD work supported traceability through commit-based image tags and recorded SHA-256 image digests.

Builds #32 and #46 provide examples of linking source revisions to published container images.

However, complete traceability across every release was not demonstrated. The target should therefore not be described as fully achieved based only on these examples.

### Target 06 – Automated testing

This was a shared contribution involving CI/CD and Quality/Security engineering.

The pipeline integrated automated application testing and PostgreSQL integration testing.

Build #32 recorded 13/13 passing tests and 97.09% coverage. Build #46 recorded 98/98 passing tests and 99.08% coverage.

Fadumo's security implementation and Yasin's controlled PR #56 experiment should be credited to their respective owners.

### Target 08 – Idle machines off

The operational target was owned by Aissatou Diallo.

I supported preparation of the Jenkins `fiveops-idle` job and the proposed weekday schedule:

- Stop TEST at 20:00.
- Start TEST at 08:00.

The Jenkins job's first build showed SUCCESS and approximately 0.52 seconds execution time, but also reported "No changes". The job remained disabled or awaiting approval.

No authorised TEST VM shutdown and restart were demonstrated. My contribution was supporting Jenkins job preparation, not completing the operational shutdown requirement.

Target 08 therefore remained partially achieved.

## 10. Critical reflection and lessons learned

The FiveOps work demonstrated how Jenkins, Docker, automated testing, security scanning, GHCR and Ansible can be integrated into a repeatable CI/CD workflow.

The successful pipeline executions showed that application tests, security checks, image publication and TEST deployment could operate together.

Build #42 also demonstrated the importance of validating deployment configuration independently from application testing and image construction. A pipeline can pass its CI stages and still correctly stop when the target environment is not configured with the required secrets.

Commit-based image tags and SHA-256 digests improve the ability to identify the source and content of a published image. However, complete release-wide traceability requires consistent evidence for every release.

The project was validated in the TEST environment. Production deployment, complete release-wide traceability, repeated performance measurements and actual automated VM shutdown/recovery were not fully demonstrated.

My main learning outcome was understanding how individual pipeline stages, configuration management, security gates and deployment validation work together, and how to investigate a failure without confusing an infrastructure configuration problem with an application or CI failure.

## 11. Supporting evidence

The following sources should be retained and linked to this contribution record:

- FiveOps GitHub repository: https://github.com/fiveops-bcu/fiveops
- Jenkinsfile and Docker configuration files in the repository.
- Jenkins main Build #32 – successful CI/CD and TEST deployment.
- Jenkins main Build #42 – Ansible TEST Vault validation failure.
- Jenkins main Build #46 – successful TEST deployment.
- PR #62 – individual contribution documentation.
- PR #66 – supporting contribution/evidence documentation.
- PR #71 – Build #42 investigation.
- PR #56 – team-controlled quality-gate experiment, credited to Yasin.
- GHCR image tags and SHA-256 digests.
- Relevant Jenkins console output, test reports and deployment verification.
- Genuine screenshots stored in the repository evidence directory.

All screenshots and reports must be checked for passwords, tokens, private keys and other sensitive values before being committed.

## 12. Remaining limitations and next steps

- Keep the evidence directory organised and ensure each screenshot corresponds to a real build, report or configuration.
- Confirm that each individual implementation claim is supported by an authored commit, pull request or clearly identified team contribution.
- Retain the distinction between TEST validation and production deployment.
- Do not claim Target 08 shutdown and recovery as completed without authorised operational evidence.
- Continue improving release traceability and repeatable timing measurements.
- Preserve the distinction between successful configured security gates and proof that an image is completely vulnerability-free.
