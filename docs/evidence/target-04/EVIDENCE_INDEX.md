# FiveOps — Target 04 / 06 supporting security audit
Prepared for Fadumo | Verification date: 2 December 2026
Original screenshots: 10, renamed only for evidence organisation.

| File | Observed result |
|---|---|
| T04_01_Jenkins_Configuration_Backup.png | Global config.xml and two root-owned backups, mode 600; latest config.xml-20261202-181947.bak. This is not a complete Jenkins home backup. |
| T04_02_Jenkins_No_Active_Builds.png | Queue empty; 0 of 2 executors busy at capture time. Recheck before changing authorization. |
| T04_03_Jenkins_Administrator_Account.png | Account username admin; managed by Abdi according to his confirmation. |
| T04_04_Jenkins_Current_Authorisation.png | Logged-in users can do anything; anonymous read disabled. Matrix not applied. |
| T04_05_TEST_SSH_Connectivity.png | BCUVMware successfully connected to TEST at 192.168.174.129 using vagrant after an initial failed authentication. Not evidence of Fadumo's individual access. |
| T04_06_TEST_VM_User_Accounts.png | vagrant (1000), deploy (1001), aissatou (1002) within selected UID range. |
| T04_07_TEST_VM_Group_Memberships.png | sudo: vagrant, deploy; docker: deploy. |
| T04_08_TEST_VM_Sudo_Permissions.png | vagrant unrestricted passwordless sudo; deploy unrestricted sudo; aissatou restricted passwordless /usr/bin/docker ps. Docker membership itself provides effectively root-level access. |
| T04_09_TEST_VM_SSH_Fingerprint.png | ED25519 host public-key fingerprint recorded in original screenshot. Compare it directly before trusting host. |
| T04_10_TEST_VM_SSH_Security.png | PermitRootLogin without-password; PubkeyAuthentication yes; PasswordAuthentication yes; KbdInteractiveAuthentication no; PermitEmptyPasswords no. |

## Additional terminal result (user-pasted text; no screenshot supplied)
```text
vagrant@fiveops-test:~$ getent passwd fadumo || echo "Fadumo account not configured"
Fadumo account not configured
```
This confirms the exact username fadumo was not found. Fadumo reports successful TEST connectivity, but her actual username and public-key assignment remain to be confirmed.

## Outstanding checks / precautions
- Confirm Fadumo's actual username and public key; use individual least-privilege access. Do not share passwords or private keys.
- Capture redacted GitHub token scope evidence from the correct credential owner's GitHub settings. No token value should appear. Actual scopes not yet verified; previously exposed credentials require rotation.
- Recheck Jenkins queue/executors and coordinate with Arkadiusz before any matrix change.
- Ensure admin explicitly retains Overall/Administer. Verify the proposed matrix before saving, retain a recovery route and verify admin access in a separate browser session immediately after applying it.
- Consider a broader protected Jenkins backup if required, in addition to the existing global configuration backup.
- Review broad deploy and vagrant privileges and SSH password/root login settings with the team; no disruptive changes were made.
- This pack is supporting evidence for Targets 04 and 06, not a claim that either target has fully passed. Matrix remains unapplied in the supplied evidence; post-change access is unverified.

Do not upload decrypted Vault contents, token values or backup configuration files to GitHub.
