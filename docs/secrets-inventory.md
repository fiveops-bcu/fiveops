# FiveOps secrets inventory

Prepared by: Fadumo Ibrahim
Updated: 23 November 2026
Related pull request: #14
Board issue: pending identification and linking.

This inventory documents planned arrangements. Ownership does not automatically grant access. Proposed access and storage must be verified with the team. No secret values are included.

| Secret name / ID | Purpose | Planned storage | Owner | Who can read / Access | Rotation |
| --- | --- | --- | --- | --- | --- |
| github-access | Jenkins repository access and reporting checks | Jenkins Credentials | Arkadiusz | Proposed: authorised Jenkins jobs and credential administrators; pending verification | 90 days proposed; team agreement pending |
| ghcr-push | Push container images to GHCR | Jenkins Credentials | Arkadiusz | Proposed: image-publishing Jenkins job and credential administrators; pending verification | 90 days proposed; team agreement pending |
| deploy-ssh | Ansible login to servers | Jenkins Credentials | Abdisalan | Proposed: deployment job and authorised credential administrators; pending verification | If leaked; routine schedule pending agreement |
| ansible-vault-pass | Decrypt Ansible Vault files | Jenkins Credentials for automation; recovery storage pending team agreement | Fadumo | Proposed: deployment job; named recovery custodians and administrator access pending verification | If leaked; routine schedule pending agreement |
| vault_db_password | Database access; separate values for test and production | Ansible Vault for each environment | Fadumo | Proposed: deployment process and application runtime for the relevant environment; pending verification | If leaked; routine schedule pending agreement |
| vault_ghcr_read_token | Allow servers to pull container images | Ansible Vault for test and production | Abdisalan | Proposed: deployment process and authorised image-pull processes on target servers; pending verification | 90 days proposed; team agreement pending |
| vault_grafana_admin_password | Grafana administrator access | Ansible Vault for monitoring | Aissatou | Proposed: monitoring provisioning process and named Grafana administrators; pending verification | If leaked; routine schedule pending agreement |
| app_secret_key (SECRET_KEY) | Signs FiveOps session cookies and API tokens | Proposed: Ansible Vault per environment, passed to the app container as `SECRET_KEY` | Fadumo | Proposed: deployment process and application runtime; pending verification | If leaked (all sessions and tokens become invalid); routine schedule pending agreement |
| app_admin_password (FIVEOPS_ADMIN_PASSWORD) | First FiveOps admin account, seeded once at start-up | Proposed: Ansible Vault per environment; change after first sign-in | Yasin | Proposed: deployment process only; pending verification | After first sign-in and if leaked |

## Vault password storage and recovery

Jenkins Credentials is the proposed operational store so the authorised deployment job can decrypt the vault files.

The earlier password-manager entry was intended as a recovery copy if the Jenkins credential became unavailable. It was not evidence that a second copy had been created or approved.

Before creating a recovery copy, the team must agree its approved storage location, named custodians, access restrictions and recovery procedure. A personal password manager is not recorded as approved storage.

If the password is exposed, rotation must include rekeying the affected vault files and updating the approved operational and recovery copies.

## Verification and traceability

- Arkadiusz reported creating github-access; its configuration and effective access still require verification.
- Confirm all four Jenkins credential IDs, job access and administrator permissions on the shared instance.
- Confirm the vault password storage, access and recovery arrangement with the team.
- The proposed 90-day periods came from the Checkpoint 2 plan; team approval and implementation remain unverified.
- Identify the relevant GitHub board issue and link it to PR #14.
- Record confirmations and supporting evidence in this PR before marking these arrangements verified.

## Handling rules

- Never include passwords, tokens, private keys or recovery codes in this file.
- Do not send secret values through chat or email.
- Revoke or rotate exposed secrets, inform the owner and record the incident in the risk log.

## Credential verification - 29 November 2026

Five credential entries were identified in the
Jenkins System store, Global domain.

| Credential ID | Purpose |
| --- | --- |
| fiveops-test-ssh | TEST VM SSH authentication |
| fiveops-test-sudo-password | Privileged deployment operations |
| fiveops-test-vault-password | Ansible Vault authentication |
| ghcr-push | Container image publishing |
| fiveops-github-ci | GitHub CI integration |

Credential existence and storage location were
verified without exposing secret values.

Effective credential permissions, token scopes,
ownership, rotation schedules and recovery
arrangements require further confirmation.

The current Jenkins authorization configuration
does not adequately enforce least privilege.
Restricting credential access is recommended.
