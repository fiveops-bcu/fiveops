# Target 05 - Fresh VM Reconstruction

## Date and responsibility

Date: 4 December 2026
Contributor: Abdisalan Awil Mohamed
Role: Platform Engineer

## Objective

Demonstrate repeatable infrastructure provisioning,
Ansible idempotency and successful application
reconstruction on a fresh virtual machine.

## Environment

- VMware and Vagrant.
- Ubuntu Server 24.04.
- Dedicated isolated rebuild VM.
- 1024 MB RAM and one virtual CPU.
- Version-controlled Ansible playbooks.
- Separate SSH keys and rebuild-only credentials.
- Application release: 7d45638.

## Execution results

| Execution | OK | Changed | Unreachable | Failed |
|---|---:|---:|---:|---:|
| Initial provisioning | 10 | 4 | 0 | 0 |
| Idempotency retest | 10 | 0 | 0 | 0 |
| Application deployment | 14 | 5 | 0 | 0 |

## Service verification

- Passwordless SSH authentication successful.
- Docker and SSH services operational.
- Docker Compose available.
- Application container running.
- PostgreSQL container healthy.
- Application health endpoint returned status OK.
- Application version confirmed as 7d45638.
- PostgreSQL accepting connections.
- Successful deployment recorded in release log.
- Rebuild VM safely powered off after verification.

## Security controls

- Dedicated rebuild SSH keys.
- Strict SSH host verification.
- Separate rebuild-only application and database secrets.
- No production credentials reused.
- No production deployment performed.
- Existing TEST and Monitoring environments preserved.

## Evidence

Execution summaries were extracted from the original
Ansible logs. Host identifiers were normalised to
rebuild and raw logs were excluded.

All 14 original screenshots have been recovered
and included in this evidence package.

The package contains 14 screenshots, three sanitised
Ansible execution summaries and this README.

Final service verification was completed at 08:20:46 UTC
on 4 December 2026.

The baseline and deployment playbooks were taken from
repository revision 7d45638. The application image was
transferred from the controller cache.

Production remained suspended and no production
deployment was performed.

## Limitations

The experiment reconstructed one isolated application
VM using version-controlled Ansible configuration.

The application image was transferred from the existing
controller cache rather than retrieved through fresh
authenticated GHCR access.

A fresh PostgreSQL database was created. Restoration
of existing customer data was not tested.

Full four-server reproducibility and live production
deployment were not demonstrated by this experiment.

## Conclusion

Single-VM infrastructure reconstruction: PASS.
Ansible baseline idempotency: PASS.
Application reconstruction: PASS.

Full Target 05 acceptance remains subject to review
against the wider infrastructure requirements.
