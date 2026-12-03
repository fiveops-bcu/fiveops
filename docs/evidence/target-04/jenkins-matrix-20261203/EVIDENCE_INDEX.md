# Target 04 — Jenkins authorisation and individual TEST access

Contributor: Abdisalan Mohamed (Platform Engineer). Evidence dates: 2–3 December 2026 (UTC).

All PNGs are original user-supplied files, renamed only. The evidence pack contains 21 screenshots from 3 December and three related TEST account screenshots from 2 December. Preparation screenshots do not independently establish effective access.

| Evidence | Observation | Original filename |
|---|---|---|
| [T04_14_Jenkins_Current_Authorisation_Audit.png](T04_14_Jenkins_Current_Authorisation_Audit.png) | Initial audit: Jenkins active; authenticated users unrestricted; matrix plugin files present; backup not found in searched path. | `image(20261203-101953).png` |
| [T04_15_Jenkins_Pre_Matrix_Backup.png](T04_15_Jenkins_Pre_Matrix_Backup.png) | Root-owned global config backup, mode 600, byte comparison passed. Not a full Jenkins backup. | `image(20261203-102049).png` |
| [T04_16_Jenkins_Individual_User_Mapping.png](T04_16_Jenkins_Individual_User_Mapping.png) | Seven user directories discovered; directory records alone do not establish active login accounts. | `image(20261203-102511).png` |
| [T04_S01_Previous_Authorisation_UI.png](T04_S01_Previous_Authorisation_UI.png) | Before change: logged-in users can do anything; anonymous read unchecked. | `image(20261203-103004).png` |
| [T04_17_Jenkins_Matrix_Preconfiguration.png](T04_17_Jenkins_Matrix_Preconfiguration.png) | Project-based matrix strategy selected; no permissions granted yet. | `image(20261203-103136).png` |
| [T04_S02_Admin_Row_Before_Permission.png](T04_S02_Admin_Row_Before_Permission.png) | Admin row added before permission assignment. | `image(20261203-103347).png` |
| [T04_18_Admin_Initial_Permission_Selection.png](T04_18_Admin_Initial_Permission_Selection.png) | Overall/Administer selected; other permissions implied; draft configuration. | `image(20261203-103535).png` |
| [T04_S03_Pre_Save_Administrator_Configuration.png](T04_S03_Pre_Save_Administrator_Configuration.png) | Draft administrator permissions and Save/Apply controls, before team members added. | `image(20261203-103807).png` |
| [T04_19_Aissatou_Jenkins_Least_Privilege.png](T04_19_Aissatou_Jenkins_Least_Privilege.png) | Proposed global Overall Read, Job Read, View Read for Aissatou. | `image(20261203-105507).png` |
| [T04_20_Fadumo_Jenkins_Least_Privilege.png](T04_20_Fadumo_Jenkins_Least_Privilege.png) | Proposed global Overall Read, Job Read, View Read for Fadumo. | `image(20261203-105957).png` |
| [T04_21_Arkadiusz_Jenkins_Least_Privilege.png](T04_21_Arkadiusz_Jenkins_Least_Privilege.png) | Proposed global Overall Read, Job Read, View Read for Arkadiusz. | `image(20261203-110101).png` |
| [T04_22_Yasin_Jenkins_Least_Privilege.png](T04_22_Yasin_Jenkins_Least_Privilege.png) | Proposed global Overall Read, Job Read, View Read for Yasin. | `image(20261203-110207).png` |
| [T04_23_Admin_Jenkins_Authorisation.png](T04_23_Admin_Jenkins_Authorisation.png) | Final proposed Overall/Administer for admin. | `image(20261203-110339).png` |
| [T04_24_Complete_Jenkins_Authorisation_Matrix.png](T04_24_Complete_Jenkins_Authorisation_Matrix.png) | Complete proposed matrix: five named accounts; anonymous and authenticated group empty. | `image(20261203-110421).png` |
| [T04_25_Jenkins_Matrix_Applied.png](T04_25_Jenkins_Matrix_Applied.png) | Post-change private browser session displays saved matrix and accessible Security page. | `image(20261203-111034).png` |
| [T04_26_Jenkins_Active_Authorisation_Verification.png](T04_26_Jenkins_Active_Authorisation_Verification.png) | 11:12:55 UTC: persisted ProjectMatrixAuthorizationStrategy, one explicit administrator and four named read-only grants; Jenkins active. | `image(20261203-111347).png` |
| [T04_11_Fadumo_Individual_VM_Account.png](T04_11_Fadumo_Individual_VM_Account.png) | 2 December: individual TEST account and SSH directory configuration. | `image(20261202-213638).png` |
| [T04_12_Fadumo_Least_Privilege_Verification.png](T04_12_Fadumo_Least_Privilege_Verification.png) | 2 December: restricted account groups, no sudo permission and locked password. | `image(20261202-214326).png` |
| [T04_13_Fadumo_SSH_Public_Key_Verification.png](T04_13_Fadumo_SSH_Public_Key_Verification.png) | 2 December: authorized_keys permissions and public-key fingerprint verification. | `image(20261202-220152).png` |

## Status

Global authorisation implementation and administrator-side verification: PASS. Independent restricted-user tests, job-level permission checks, pipeline regression, wider VM and credential audit: pending. Overall Target 04 remains partial.

The additional Jenkins directory records `ymmiah` and `noreply` were not granted global permissions; their purpose and effective automation access must be confirmed. The screenshots contain account identifiers and local configuration metadata: review before sharing beyond the authorised project repository. No raw config backup, secret values, private keys or tokens are included.

## Additional monitoring VM evidence — 3 December 2026

| Evidence | Observation |
|---|---|
| [T04_39](T04_39_Monitoring_VM_Account_Privilege_Audit.png) | Identified root-equivalent Docker privileges for Aissatou. |
| [T04_40](T04_40_Monitoring_VM_SSH_Security_Verification.png) | Verified locked password, SSH key permissions and authentication settings. |
| [T04_41](T04_41_Monitoring_Restricted_Docker_Access.png) | Configured and validated restricted Docker container listing. |
| [T04_42](T04_42_Monitoring_Least_Privilege_Verification.png) | Removed unrestricted Docker membership and verified restricted access. All six monitoring containers remained running. |
| [T04_43](T04_43_Monitoring_Remaining_Session_Verification.png) | No remaining processes observed under Aissatou's account. |

### Evaluation

Monitoring VM Docker privilege remediation: PASS.

Residual risks: password authentication remains enabled at server level, key-based root SSH login remains permitted, and the Vagrant administrative account retains elevated privileges.

Independent confirmation of Aissatou's revised operational access remains outstanding.

Screenshots T04_27 to T04_38 are currently unavailable. Their absence does not establish failure or successful verification of the associated controls.

Platform-side monitoring access-control remediation has passed within the tested scope. Full Target 04 acceptance remains subject to outstanding team-level verification and residual security risks.
