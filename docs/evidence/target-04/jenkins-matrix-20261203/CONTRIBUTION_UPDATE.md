
## Target 04 — Jenkins matrix authorisation and TEST access — 3 December 2026

- Completed individual TEST account configuration for Fadumo on 2 December: UID 1003, SSH directory mode 700, authorized_keys mode 600, locked password, no sudo or Docker group privileges and matching ED25519 public-key fingerprint. Server-side configuration was documented in commit `71319aa`; Fadumo subsequently reported successful independent SSH authentication in PR #73.
- Audited Jenkins on BCUVMware and identified the previous unrestricted authenticated-user authorisation. Confirmed Matrix Authorization plugin files and created a root-owned, mode-600 global configuration backup with byte comparison PASS.
- Configured project-based matrix authorisation: `admin` has Overall/Administer; `aissatou`, `arkadiusz`, `fadumo` and `yasin` have explicit global Overall/Read, Job/Read and View/Read. No global grants for Anonymous or Authenticated Users. Applied configuration and accessed Security in a separate private browser session.
- At 11:12:55 UTC on 3 December, verified the persisted `ProjectMatrixAuthorizationStrategy` and active Jenkins service.
- Global matrix implementation and administrator-side verification: PASS. Independent restricted-user access checks, effective job-specific permissions, pipeline regression, broader VM access and credential-scope/rotation checks remain outstanding. No claim of comprehensive least privilege or full Target 04 acceptance.

Evidence: [Target 04 matrix implementation and verification](../evidence/target-04/jenkins-matrix-20261203/EVIDENCE_INDEX.md).

## Monitoring VM security remediation - 3 December 2026

- Identified excessive Docker group privileges.
- Implemented restricted container-listing permissions.
- Removed unrestricted Docker access for Aissatou.
- Verified direct Docker access was denied.
- Preserved all six running monitoring containers.
- Verified SSH permissions and locked account password.
- Confirmed no remaining processes under Aissatou's account.

Monitoring privilege remediation: PASS within the tested scope.

Independent operational access confirmation and residual SSH security risks remain outstanding.

Supporting evidence: T04_39 to T04_43.
