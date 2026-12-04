# Trusted Production Deployment

## Security assessment - 4 December 2026

- Existing Jenkins uses a shared built-in execution node.
- Jenkins belongs to the rootful Docker group.
- Production folder permissions have been configured.
- Folder permissions alone do not provide execution isolation.
- Windows host has insufficient available RAM for another VM.

## Proposed architecture

- Preserve the existing TEST CI/CD workflow.
- Use a separate trusted Jenkins execution environment.
- Prevent untrusted PR builds from accessing production.
- Store production credentials only in the trusted environment.
- Use the existing deploy-prod.yml playbook.
- Independently validate release provenance and image digest.
- Require authorised approval before production deployment.
- Support passphrase-protected SSH authentication.
- Retain strict SSH host-key verification.
- Verify application health, version and rollback.

## Required production credentials

- fiveops-prod-ssh
- fiveops-prod-vault-password
- fiveops-prod-sudo-password

## Outstanding acceptance requirements

- Provision trusted execution infrastructure.
- Securely migrate production configuration and encrypted Vault.
- Rotate production secrets potentially exposed to shared CI.
- Validate the trusted deployment pipeline.
- Verify production connectivity, deployment and rollback.

Production deployment remains disabled until acceptance
requirements are satisfied.

## Pipeline validation - 4 December 2026

- Jenkins declarative syntax validation: PASS.
- Temporary validation API token revoked.
- Dedicated production safety validation job created.
- Build 5: default safety gate executed successfully
  and trusted production workflow skipped.
- Build 6: mandatory safety lock enforced.
- Build 6 intentionally failed before deployment.
- Production credentials were not accessed.
- No production deployment was attempted.

The safety lock remains enabled.
Trusted infrastructure and live deployment validation
remain outstanding.
