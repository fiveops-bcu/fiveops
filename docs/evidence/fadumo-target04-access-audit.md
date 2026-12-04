# Target 04 – Access Control and Least Privilege Audit

**Auditor:** Fadumo Ibrahim  
**Role:** Quality and Security Engineer  
**Project:** FiveOps – Evolving Ltd  
**Audit date:** 25 November 2026  
**Status:** Partially verified – further validation required

## 1. Audit objective

The purpose of this audit is to verify that GitHub, Jenkins and virtual machine access is managed through individual accounts, appropriate permissions and two-factor authentication wherever supported.

The audit supports Target 04 of the FiveOps evaluation plan.

## 2. Access control findings

| Control | Observation | Status |
| --- | --- | --- |
| GitHub individual account | Personal account used to access the repository. | Verified for own account |
| GitHub two-factor authentication | Enabled on my individual account. | Verified for own account |
| Main branch protection | Direct commits restricted; changes submitted through pull requests. | Verified for own account |
| Repository administration | Repository administration options unavailable to my account. | Restricted access observed |
| Jenkins individual accounts | Account and authorization settings inspected. | Further verification required |
| Jenkins least privilege | Broad permissions for authenticated users identified as a security concern. | Improvement required |
| Jenkins administrator account | Build history shows activity initiated by an account named admin. Shared use has not been established. | Further verification required |
| Jenkins credentials | Existing GitHub, SSH, sudo and Ansible Vault credential entries inspected without accessing secret values. | Partially verified |
| GHCR publishing | Dedicated ghcr-push credential identified in Jenkins. | Partially verified |
| Virtual machine access | Individual accounts, groups and sudo permissions require further auditing. | Pending |
| Team-wide 2FA | Organisation and team 2FA evidence collected. | Partially verified |

## 3. Identified risks and recommendations

### Excessive Jenkins permissions

Broad permissions may allow authenticated users to modify pipeline configurations or access sensitive administrative functions beyond their responsibilities.

Recommendation: Implement role-based or matrix-based authorization and assign permissions according to individual responsibilities.

### Administrator accountability

An administrator account appears in Jenkins build history. This does not establish whether the account is shared.

Recommendation: Confirm administrator account ownership and ensure privileged activities are attributable to named individuals.

### Credential protection

Jenkins credentials are present, but their effective permissions and availability to untrusted builds require further verification.

Recommendation: Restrict credential access to authorised jobs, apply least privilege and prevent secrets from appearing in repositories or build logs.

### GitHub integration

An HTTP 403 commit-status error was identified during Jenkins investigation.

Recommendation: Review the integration token permissions and grant only the access required to publish commit statuses.

## 4. Evidence

- GitHub protected branch notification.
- GitHub restricted repository settings.
- Jenkins account and authorization inspection.
- Jenkins credential inventory inspection.
- Jenkins build history.
- Security pipeline [PR #26](https://github.com/fiveops-bcu/fiveops/pull/26).

Redacted screenshots will be added following evidence review. No passwords, private keys or token values are included in this audit.

## 5. Outstanding validation

- Confirm GitHub team membership and assigned roles.
- Verify two-factor authentication across relevant team accounts.
- Confirm Jenkins administrator ownership and individual permissions.
- Review VM users, groups and sudo privileges with Abdisalan.
- Verify GHCR credential permissions and trusted-build restrictions.
- Retest access controls following approved configuration changes.

## 6. Audit conclusion

The initial audit demonstrates that GitHub branch protection and restricted repository administration are operating for the audited account.

However, Jenkins least privilege, administrator accountability, team-wide two-factor authentication and virtual machine access require further verification.

Target 04 remains partially verified and cannot yet be recorded as passed.

## 7. References

- [FiveOps evaluation plan](../evaluation.md)
- [FiveOps definition of done](../definition-of-done.md)
- [FiveOps secrets inventory](../secrets-inventory.md)
- [NIST SP 800-53 Rev. 5 – Security and Privacy Controls](https://doi.org/10.6028/NIST.SP.800-53r5)
- [Jenkins security documentation](https://www.jenkins.io/doc/book/security/)


## 8. Updated access-control audit - 29 November 2026

| Control | Finding | Status |
| --- | --- | --- |
| VM users and sudo | Awaiting confirmation from infrastructure engineer. | Pending |
| Team-wide 2FA | Organisation and team 2FA screenshots collected. | Evidence collected |
| Jenkins individual accounts | Four named accounts and one admin account identified. Admin account ownership requires confirmation. | Partially verified |
| Jenkins authorization | Logged-in users can do anything. Anonymous read access is disabled. | Not met |
| GHCR publishing | Dedicated ghcr-push credential identified in Jenkins. | Partially verified |
| Jenkins authentication | Jenkins user database enabled and public registration disabled. | Verified |
| Production approval | Restricted to named users yasin and Aissatou according to the Jenkinsfile. | Verified |

### Critical evaluation

Target 04 remains partially satisfied. Individual
accounts improve accountability, but the current
Jenkins authorization strategy does not enforce
least privilege.

Matrix-based or role-based authorization is
recommended to restrict administrative permissions
and provide appropriate access to team members.

No live security settings were changed during
the audit to avoid disrupting the shared pipeline.

## Team Leader reconciliation — 29 November 2026

Fadumo subsequently verified organisation-wide 2FA
enforcement, secure authentication methods and
2FA enabled for all five organisation members.

Evidence:
https://github.com/fiveops-bcu/fiveops/pull/54#issuecomment-7259773189

This supersedes the earlier pending team-wide 2FA entry.

Jenkins least privilege, administrator accountability,
credential scope and VM user permissions remain outstanding.
Target 04 remains partially verified.

## Access Control Verification - 2 December 2026

### Individual TEST VM access

An individual ED25519 SSH key was generated and the public key was provided to Abdi for authorised account configuration. Successful SSH authentication was independently verified.

| Verification | Result |
|---|---|
| Username | fadumo |
| Hostname | fiveops-test |
| User ID | 1003 |
| Group memberships | fadumo, users |
| SSH authentication | Successful |
| Non-interactive sudo check | Password required |

The results demonstrate individual account access and improved accountability compared with shared credentials.

The sudo check confirmed that passwordless sudo was not available during testing. However, this result alone does not establish that all administrative permissions are denied.

### Administrator verification

Abdi confirmed the following on 2 December 2026:

- Jenkins configuration backup completed.
- Jenkins admin account ownership confirmed.
- TEST VM SSH host fingerprint verified.
- VM accounts and group memberships reviewed.
- Effective sudo permissions reviewed.
- SSH password authentication disabled for the individual account.
- Individual account configured without administrative permissions.

The administrator's consolidated evidence pack requires review before all findings can be independently confirmed.

### Outstanding controls

- Apply and verify Jenkins matrix-based permissions.
- Review administrator-side VM security evidence.
- Confirm GitHub token permissions and credential scope.
- Upload redacted security verification screenshots.

### Updated audit conclusion

Individual TEST VM access has been successfully verified. This strengthens accountability and supports least-privilege access control in accordance with NIST SP 800-53 Rev. 5 (NIST, 2020).

Target 04 remains partially verified until the outstanding Jenkins permissions and credential controls have been validated.
## Administrator evidence update - 2 December 2026

The administrator-provided security evidence has been added to the repository to support the Target 04 access-control audit.

The evidence covers Jenkins configuration backup, administrator account verification, current authorisation settings, TEST VM user accounts, group memberships, sudo permissions, SSH host fingerprint and SSH security configuration.

### Supporting evidence

- [Administrator security evidence index](security/admin-verification/EVIDENCE_INDEX.md)
- [Individual SSH access verification](security/T04_Individual_SSH_Access_Verified.png)

### Remaining limitations

Jenkins matrix-based permissions and GitHub token scope require further verification. Target 04 therefore remains partially verified rather than fully passed.

## Jenkins access-control verification - 3 December 2026

Project-based matrix authorisation was implemented by Abdi and verified at 11:12 UTC on 3 December 2026.

Independent security verification completed by Fadumo:

- PASS: Named Jenkins account successfully authenticated.
- PASS: Administrative access denied due to missing Overall/Manage and Overall/Administer permissions.
- PASS: Unauthenticated dashboard access redirected to the Jenkins login page.
- PASS: Individual TEST VM SSH access previously verified.

### Supporting evidence

- [Restricted user access](security/T04_04_Restricted_User_Access.png)
- [Anonymous access verification](security/T04_05_Anonymous_Access_Disabled.png)
- [Team matrix implementation evidence](https://github.com/fiveops-bcu/fiveops/tree/main/docs/evidence/target-04/jenkins-matrix-20261203)

### Critical evaluation

The implemented configuration reduces excessive permissions and improves accountability for Evolving Ltd. Independent testing confirms that administrative access is restricted for the auditing account.

However, named administrator accountability, shared administrator removal, effective job-specific permissions, credential scopes and pipeline regression testing require further verification.

Target 04 remains partially achieved, with significant improvement in access-control enforcement.

## Final Target 04 evidence consolidation - 4 December 2026

Reviewed the administrator-provided screenshots T04_23-T04_26 and supporting documentation, alongside independent security verification completed on 3 December 2026.

### Matrix authorisation findings

- Project-based matrix authorisation has been successfully implemented by the Platform Engineer.
- The designated admin account holds Overall/Administer permission.
- Ordinary team members have restricted global Overall/Read, Job/Read and View/Read permissions.
- Anonymous and Authenticated Users groups have no explicit global permission grants.
- Administrator-side verification confirms that the configuration was applied and persisted.

### Acceptance criteria evaluation

| Security control | Result |
|---|---|
| GitHub 2FA for all five team members | PASS |
| Project-based matrix authorisation | PASS |
| Administrator permission restricted to designated admin account at global level | PASS |
| Restricted global permissions for ordinary team members | PASS |
| Independent named-user authentication | PASS |
| Administrative access denied for auditing account | PASS |
| Anonymous dashboard access restricted | PASS |
| Individual TEST VM SSH authentication | PASS |
| Monitoring VM privilege remediation | PASS - team evidence |
| Exclusive ownership of administrator account | Outstanding |
| Complete removal of shared administrator access | Outstanding |
| Effective job-specific permissions | Outstanding |
| Credential scopes and rotation | Outstanding |
| Post-configuration pipeline regression testing | Outstanding |
| Comprehensive VM access verification | Outstanding |

### Supporting evidence

- [T04_23 - Administrator authorisation](target-04/jenkins-matrix-20261203/T04_23_Admin_Jenkins_Authorisation.png)
- [T04_24 - Complete authorisation matrix](target-04/jenkins-matrix-20261203/T04_24_Complete_Jenkins_Authorisation_Matrix.png)
- [T04_25 - Matrix applied](target-04/jenkins-matrix-20261203/T04_25_Jenkins_Matrix_Applied.png)
- [T04_26 - Active authorisation verification](target-04/jenkins-matrix-20261203/T04_26_Jenkins_Active_Authorisation_Verification.png)
- [Supporting evidence index](target-04/jenkins-matrix-20261203/EVIDENCE_INDEX.md)
- [Independent restricted-user verification](security/T04_04_Restricted_User_Access.png)
- [Independent anonymous-user verification](security/T04_05_Anonymous_Access_Disabled.png)

### Merged team contributions

- [PR #74 - Independent Jenkins verification](https://github.com/fiveops-bcu/fiveops/pull/74)
- [PR #76 - Jenkins matrix implementation](https://github.com/fiveops-bcu/fiveops/pull/76)
- [PR #77 - Monitoring VM security remediation](https://github.com/fiveops-bcu/fiveops/pull/77)

### Final critical evaluation

The combined implementation and independent verification evidence demonstrates measurable improvement in access-control enforcement for Evolving Ltd. Restricting administrative privileges reduces the risk of unauthorised configuration changes and supports individual accountability.

The separation of implementation and independent security verification also strengthens assurance and demonstrates effective collaboration between the Platform Engineer and Quality and Security Engineer.

Target 04 remains PARTIALLY ACHIEVED. Successful global matrix implementation does not independently establish complete least privilege or prove that all shared administrator access has been eliminated. Outstanding controls require further verification before full acceptance can be justified.

### Final screenshot review - 4 December 2026

Screenshots T04_23 to T04_26 were reviewed. The evidence confirms that project-based matrix authorisation is configured and active. Only the admin account holds Overall/Administer permissions. The four ordinary team members hold global Overall/Read, Job/Read and View/Read permissions. Anonymous and Authenticated Users have no global permissions. Public registration is disabled.

Independent restricted-user and anonymous-access tests support these findings.

Exclusive administrator account ownership, effective job-level permissions, credential scopes and pipeline regression testing remain outstanding. Target 04 therefore remains partially achieved.
