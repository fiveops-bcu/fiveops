# Idle shutdown of non-production servers (Target 08)

Status: **implemented, not yet evidenced.** No live shutdown has been run.
Target 08 stays *Pending* in `docs/evaluation.md` until the steps under
*Evidence to collect* are done on the real TEST server.

## What it does

`ansible/playbooks/idle-shutdown.yml` runs against the TEST server
(`app` group). It powers the server off only when **all** of these hold:

| Check | Default |
| --- | --- |
| Local time is outside working hours | before 07:00 or from 19:00, Europe/London |
| Nobody is logged in (`who`), ignoring the account Ansible connects as (`deploy`) | 0 users |
| 5-minute load average is low | below 0.5 |

Safety rails:

- **Dry run by default** (`idle_shutdown_dry_run: true`): it only logs what it would do.
- **Never production:** it fails if `fiveops_environment` is `production`
  or the hostname is `fiveops-production` / `fiveops-prod`.
- `shutdown -h +2` gives a logged-in user two minutes to cancel with `sudo shutdown -c`.

Every run appends one line to `/var/log/fiveops-idle-shutdown.log` on the
server and prints it in the Jenkins console, for example:

```
2026-11-29T18:44:00Z IDLE-SHUTDOWN DRY-RUN host=fiveops-test local_hour=18 users=0 load5=0.51 decision=WOULD-SHUTDOWN
```

`decision` is `SKIP`, `WOULD-SHUTDOWN` (dry run) or `SHUTDOWN` (live).

## Scheduling

`jenkins/idle-shutdown.Jenkinsfile` is a separate Pipeline job that runs
every evening between 20:00 and 20:59 Europe/London (`H 20 * * *`). It
reuses the existing Jenkins credentials `fiveops-test-ssh` and
`fiveops-test-sudo-password` and the Jenkins-side inventory
`/var/lib/jenkins/.config/fiveops/test.ini`. The `DRY_RUN` parameter is
ticked by default.

Set-up (Jenkins admin):

1. New Item → Pipeline → name `FiveOps-Idle-Shutdown`.
2. Pipeline script from SCM → this repository, branch `main`,
   script path `jenkins/idle-shutdown.Jenkinsfile`.
3. Build once manually so Jenkins registers the cron trigger.

Manual run from an admin machine:

```bash
ansible-playbook -i ansible/inventory/test/hosts.ini \
  ansible/playbooks/idle-shutdown.yml -u deploy -K            # dry run
ansible-playbook -i ansible/inventory/test/hosts.ini \
  ansible/playbooks/idle-shutdown.yml -u deploy -K \
  -e idle_shutdown_dry_run=false                              # live
```

Starting the VM again is manual (VMware: power on; Vagrant: `vagrant up test`).

## Evidence to collect for Target 08

1. Three nightly dry-run builds showing `decision=WOULD-SHUTDOWN` (or `SKIP` with the reason).
2. Team approval to go live, recorded in `docs/decision-log.md`.
3. One live build: console line with `decision=SHUTDOWN`, the build URL and
   timestamp, and the VM power state (VMware/VirtualBox shows *Powered off*).
4. `/var/log/fiveops-idle-shutdown.log` from the server after it is started again.

## Verified so far (29 Nov 2026, local check only)

On a local Linux host with `ansible-core 2.21`: syntax check and
`ansible-lint` (production profile) pass; dry runs gave `SKIP` inside
working hours and `WOULD-SHUTDOWN` outside them; a live run in `--check`
mode reached the power-off task without executing it; the production guard
failed the run as intended. None of this is evidence from the real TEST server.
