# Production final safety evidence — 4 December 2026

## Result

Production infrastructure and a locked deployment pipeline have been prepared. Syntax validation passed; the default gate executed and the trusted workflow was skipped in Build #5; Build #6 intentionally failed before deployment when enabled. These are safety tests of the inline validation job, not live production deployment or runtime validation of the unreachable stages. The Build #5 screenshot does not show its final result line.

## Security decision

Keep production suspended and the mandatory safety lock enabled. The existing Jenkins controller has one shared built-in execution node; the Jenkins service account is in the rootful Docker group. Folder-level permissions do not provide host isolation. Host free RAM was reported as 1.54 GB and the controller had 1.6 GiB available with 1.4 GiB swap used. Separate trusted infrastructure is not currently available. Do not add production credentials to this controller. The encrypted production Vault already created on the shared controller requires secure migration and rotation of potentially exposed secrets before activation. Independent provenance verification, approved identity checks, isolated infrastructure, SSH connectivity, production deployment, monitoring and rollback remain outstanding. No compromise is asserted.

## Evidence index

| Screenshot | Observation |
|---|---|
| [PROD_59_Jenkins_Credential_Stores.png](PROD_59_Jenkins_Credential_Stores.png) | Existing global credentials; no production credential bindings present. |
| [PROD_60_Dedicated_Production_Folder.png](PROD_60_Dedicated_Production_Folder.png) | Dedicated production folder created. |
| [PROD_61_Authorisation_Strategy.png](PROD_61_Authorisation_Strategy.png) | Project-based matrix authorisation selected. |
| [PROD_62_Production_Folder_Access_Matrix.png](PROD_62_Production_Folder_Access_Matrix.png) | Configured restricted folder matrix; effective access not independently tested. |
| [PROD_63_Existing_Jenkins_Execution_Node.png](PROD_63_Existing_Jenkins_Execution_Node.png) | Only built-in execution node available. |
| [PROD_68_Production_Pipeline_Syntax_Validation.png](PROD_68_Production_Pipeline_Syntax_Validation.png) | Jenkinsfile successfully validated. |
| [PROD_69_Temporary_API_Token_Revoked.png](PROD_69_Temporary_API_Token_Revoked.png) | Temporary token removed; existing token retained. |
| [PROD_70_Production_Safety_Validation_Job.png](PROD_70_Production_Safety_Validation_Job.png) | Correct nested validation job created. |
| [PROD_71_Production_Disabled_Safety_Test.png](PROD_71_Production_Disabled_Safety_Test.png) | Build #5 default gate message and skipped workflow; final build result not visible in this screenshot. |
| [PROD_72_Production_Safety_Lock_Verification.png](PROD_72_Production_Safety_Lock_Verification.png) | Build #6 intentional failure; deployment and approval skipped. |
| [PROD_70A_Incomplete_Script_Compilation_Error.png](PROD_70A_Incomplete_Script_Compilation_Error.png) | Build #3 incomplete pasted script failed compilation; later corrected. |

Original screenshots are copied without modification. The checksums cover this README and all included screenshots.
