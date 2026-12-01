# Target 03 — Release traceability evidence

**Owner:** Yasin Mohammed Miah (Team Leader)  
**Evidence collection:** 29 November 2026 (UTC)  
**Scope:** TEST environment  
**Result:** Demonstrated TEST release traceability; full Target 03 remains partial because production and release-wide compliance are unverified.

## Release comparison

| Field | Historical release | Observed live TEST release |
|---|---|---|
| Git revision | `c4da1e1` | `26bab75` |
| PR | [#57](https://github.com/fiveops-bcu/fiveops/pull/57) | [#64](https://github.com/fiveops-bcu/fiveops/pull/64) |
| Reviewer | AbdiAwil | ymmiah |
| Jenkins main build | [#32](https://win-d52ppdakv0f.tailc7815e.ts.net/job/FiveOps-Pipeline/job/main/32/) | [#38](https://win-d52ppdakv0f.tailc7815e.ts.net/job/FiveOps-Pipeline/job/main/38/) |
| Tests passed | 13 | 21 |
| Coverage | 97.09% | 97.66% |
| TEST release log | 2026-11-28T23:12:09Z DEPLOY c4da1e1 SUCCESS | 2026-11-29T18:31:12Z DEPLOY 26bab75 SUCCESS |
| Live runtime | Historical deployment only; not the current container | HTTP 200 health/version and matching registry digest observed on 29 November |

Build #32 digest: `sha256:a6a5c9e77da9516aef60becf6541fbf81a491da2b92b2a471a8748a53822a89f`

Build #38 digest: `sha256:769acbd56a247ff710c835221cf767431db1c3693621c8bdcef18078c1fa858b`

The Build #38 image digest matches the running TEST image in the collected screenshots. The earlier Build #32 release must not be described as the currently running version.

## Screenshot index

| Evidence file | Description |
|---|---|
| [T03_01_Git_Commit.png](T03_01_Git_Commit.png) | Historical release: Git commit c4da1e1. |
| [T03_02_PR_Review_Approval.png](T03_02_PR_Review_Approval.png) | PR #57 approval and merge. |
| [T03_03_Jenkins_Build_32.png](T03_03_Jenkins_Build_32.png) | Successful Build #32, revision and archived artifacts. |
| [T03_03A_Jenkins_Build_Retention.png](T03_03A_Jenkins_Build_Retention.png) | Build #32 marked for indefinite retention. |
| [T03_04_Test_Results_Coverage.png](T03_04_Test_Results_Coverage.png) | Build #32: 13 tests passed; 97.09% coverage. |
| [T03_05_Gitleaks_Scan.png](T03_05_Gitleaks_Scan.png) | Build #32 baseline Gitleaks scan: 54 commits, no leaks found. |
| [T03_06_Bandit_Scan.png](T03_06_Bandit_Scan.png) | Build #32 Bandit configured gate results. |
| [T03_07_Trivy_Scan_Configuration.png](T03_07_Trivy_Scan_Configuration.png) | Build #32 Trivy policy command; not a complete results screenshot. |
| [T03_08_GHCR_Image_Digest.png](T03_08_GHCR_Image_Digest.png) | Build #32 archived immutable image reference. |
| [T03_09_Ansible_Deployment.png](T03_09_Ansible_Deployment.png) | Build #32 successful TEST deployment recap; production approval skipped. |
| [T03_10_Live_TEST_Health_Version.png](T03_10_Live_TEST_Health_Version.png) | 29 November live TEST responses: HTTP 200, version 26bab75, observed from monitoring VM. |
| [T03_11_Running_Docker_Image.png](T03_11_Running_Docker_Image.png) | Current TEST running image, repository digest and database health. |
| [T03_11A_TEST_VM_SSH_Access.png](T03_11A_TEST_VM_SSH_Access.png) | Supporting evidence of SSH access to fiveops-test. |
| [T03_12_Release_Audit_Log.png](T03_12_Release_Audit_Log.png) | TEST release log entries for c4da1e1 and 26bab75; last_good_tag 26bab75. |
| [T03_13_Current_Release_Jenkins_Build.png](T03_13_Current_Release_Jenkins_Build.png) | Successful Build #38, revision 26bab75. |
| [T03_13A_Jenkins_Main_Build_History.png](T03_13A_Jenkins_Main_Build_History.png) | Build #38 last successful at capture; later builds #39 and #40 failed. |
| [T03_14_Current_Release_Image_Digest.png](T03_14_Current_Release_Image_Digest.png) | Build #38 archived image digest matches observed running image. |
| [T03_15_Current_Release_PR_Approval.png](T03_15_Current_Release_PR_Approval.png) | Merged PR #64 and reviewer approval. |
| [T03_16_Current_Release_Test_Coverage.png](T03_16_Current_Release_Test_Coverage.png) | Build #38: 21 tests passed; 97.66% coverage. |
| [T03_17_Current_Release_Trivy_Results.png](T03_17_Current_Release_Trivy_Results.png) | Build #38 partial Trivy summary; visible OS and package results show zero under configured gate. |

## Limitations and handling

- Build #32 Trivy policy is captured, but its complete result summary is not included. Build #38 Trivy summary is partial. Successful gates do not establish that the images contain no vulnerabilities.
- Build #39 and #40 failures appear in the captured history; the latest main revision must not be described as successfully deployed on this evidence.
- Production deployment and every-release traceability remain unverified. No production acceptance pass is claimed.
- Screenshots are original, unmodified copies. Review and redact personal email addresses, internal network details and any sensitive information as appropriate before repository upload or public sharing. The archive does not constitute a completed secrets audit.
- Related issue: [#21](https://github.com/fiveops-bcu/fiveops/issues/21).
