# Target 05 - Infrastructure Reproducibility

Contributor: Abdisalan Mohamed
Role: Platform Engineer
Date: 29 November 2026
Related issue: #18

## Acceptance Criteria

- Infrastructure provisioned from version-controlled source.
- Second Ansible provisioning run returns changed=0.
- Fresh VM rebuild restores expected services.

## Verified Infrastructure

| Server | Provider | Status |
|---|---|---|
| Jenkins | BCU VMware Golden Image | Running |
| TEST | Vagrant VMware Desktop | Running |
| Monitoring | Vagrant VMware Desktop | Running |
| Production | Planned | Runtime validation pending |

## Vagrant Validation

TEST:
- Ubuntu 24.04
- RAM: 1536 MB
- CPU: 1 vCPU
- Vagrant validation: PASS

Monitoring:
- Ubuntu 24.04
- RAM: 2048 MB
- CPU: 2 vCPUs
- Vagrant validation: PASS

VMware confirmed three running virtual machines.
All three servers were connected to Tailscale.

## Ansible Idempotency

Previously recorded results from 27 November 2026:

Run 1 - 20:50:52 UTC:
test : ok=10 changed=0 unreachable=0 failed=0

Run 2 - 20:51:14 UTC:
test : ok=10 changed=0 unreachable=0 failed=0

Source: docs/contributions/abdisalan.md

Both reported runs demonstrate TEST baseline
idempotency. Original standalone execution logs
were not located during the evidence search.

## Service Verification

- Jenkins service: active.
- TEST application health: OK.
- PostgreSQL: healthy.
- Grafana database: OK.
- Prometheus: ready.
- Loki readiness: HTTP 200.
- Alloy: running.
- TEST and Monitoring SSH connectivity: successful.
- Direct Jenkins TCP connectivity: successful.

## Infrastructure Configuration Differences

The repository Vagrantfile defines four planned VMs
using VirtualBox settings and Ansible provisioning.

The operational TEST and Monitoring VMs use VMware
Desktop with separate local Vagrantfiles.

The local Vagrantfiles passed validation but do not
automatically execute Ansible provisioning.

## Hardware Limitation

Total host RAM: 15.71 GB.
Available RAM: 0.58 GB at the time of assessment.

A fresh VM rebuild was deferred to avoid disrupting
the existing infrastructure and team activities.

Production deployment remains unverified.

## Evaluation Result

PARTIAL - TEST infrastructure idempotency demonstrated.

Fresh VM rebuild, original raw provisioning evidence
and complete four-server validation remain outstanding.

No full Target 05 pass is claimed.
