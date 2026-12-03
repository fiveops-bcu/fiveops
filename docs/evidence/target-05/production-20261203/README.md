# Production VM provisioning constraint — 3 December 2026

Contributor: Abdisalan Mohamed (Platform Engineer)
Related evaluation: Target 05 (infrastructure reproducibility); production runtime validation remains outstanding. Related issue: #18.

## Evidence and measured result

| Measurement | Result |
|---|---:|
| Windows host visible physical RAM | 15.71 GB |
| Available physical RAM | 0.48 GB |
| Planned production VM memory | 1.50 GB |
| Difference | 1.02 GB |

The original PowerShell screenshot records the host memory assessment and the listed process working sets. At this observation, available physical memory was below the planned production VM allocation, before allowing for additional host/virtualisation overhead. The earlier Vagrant and connectivity checks did not identify a running production VM; they do not prove that no production VM exists elsewhere.

**Decision:** Defer production provisioning on this host to avoid disrupting existing Jenkins, TEST and Monitoring services. Production deployment configuration exists, but live production provisioning, connectivity and deployment remain unverified. A fresh VM rebuild and full infrastructure validation are not claimed as completed. This is limitation evidence, not proof of Target 04 or Target 05 acceptance.

The repository Vagrantfile specifies VirtualBox settings and generates `fiveops-prod`; the production deployment playbook expects `fiveops-production`. Reconcile the provider and hostname before provisioning, and configure the inventory with the verified production address. Reassess host capacity or arrange an alternative host before deployment.

## Original screenshot

![Windows host resource assessment showing 15.71 GB total and 0.48 GB available physical RAM](PROD_01_Insufficient_Host_RAM.png)

Original upload: `image(20261203-143852).png`. Renamed only; no image editing. SHA-256 recorded in `SHA256SUMS.txt`.

References: [Vagrantfile](../../../../Vagrantfile), [production inventory](../../../../ansible/inventory/prod/hosts.ini), [production deployment playbook](../../../../ansible/playbooks/deploy-prod.yml), [earlier Target 05 evidence](../README.md).
