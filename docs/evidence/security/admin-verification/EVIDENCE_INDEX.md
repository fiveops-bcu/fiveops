# Administrator-supplied security evidence — 2 December 2026

Source: Abdi's evidence pack, captured before Fadumo's individual account was created. Cropped copies remove connection banners and browser address bars where applicable. Original pack retained privately.

- 01: Global Jenkins configuration backup; not a full installation backup.
- 02: No active builds at capture time only.
- 03: Jenkins admin username; ownership confirmed by Abdi.
- 04: Authenticated users had unrestricted access; anonymous read disabled. Matrix not applied.
- 06: VM accounts at capture time.
- 07: Group memberships at capture time.
- 08: Broad sudo privileges for vagrant and deploy; restricted docker ps for aissatou.
- 09: ED25519 public host fingerprint, confirmed by Abdi.
- 10: Global SSH settings showed password authentication enabled. Individual account restrictions were subsequently reported by Abdi.

Screenshot 05 omitted because Fadumo's own subsequent SSH evidence is more relevant and the original contains network addresses. See ../T04_Individual_SSH_Access_Verified.png for individual login, identity and non-interactive sudo check. The latter does not establish absence of all sudo permissions.

Pending: Jenkins matrix application and post-change verification, GitHub token scope, and administrator-side effective permissions for the new account. Target 04 remains partially verified. No claim of full Target 06 completion.
