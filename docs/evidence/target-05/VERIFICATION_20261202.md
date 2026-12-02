# Target 05 — Infrastructure reproducibility
Verification date: 2 December 2026. Platform Engineer: Abdisalan Mohamed.

Original screenshots included: 18/18.

| Screenshot | Observed result |
|---|---|
| `T05_01_Infrastructure_Status.png` | Jenkins active and TEST/Monitoring listed online in Tailscale. |
| `T05_02_Ansible_Repository_Configuration.png` | Clean evidence branch at 502cfe6; playbooks and inventories present. |
| `T05_03_Ansible_Environment_Validation.png` | Ansible Core 2.21.5 and explicit public-key requirement. |
| `T05_04_TEST_Inventory_And_Key_Discovery.png` | TEST-only inventory and candidate public keys. |
| `T05_05_Deployment_Key_Verification.png` | Selected public-key fingerprint matches authorised TEST deploy key. |
| `T05_06_Ansible_Syntax_Validation.png` | Baseline playbook syntax check passed. |
| `T05_07_Ansible_TEST_Connectivity.png` | Ansible ping succeeded using operational VMware address. |
| `T05_08_Ansible_Provisioning_Check_Mode.png` | Dry run: ok=10 changed=0 unreachable=0 failed=0. |
| `T05_09_Ansible_First_Actual_Run.png` | Actual run: ok=10 changed=0 unreachable=0 failed=0. |
| `T05_10_Ansible_Second_Run_Idempotency.png` | Second actual run: ok=10 changed=0 unreachable=0 failed=0. |
| `T05_11_Post_Provisioning_Service_Health.png` | Docker and SSH active; PostgreSQL healthy; application health OK; version af5a5c4. |
| `T05_12_Vagrantfile_Syntax_Validation.png` | Ruby syntax check passed, not full provider validation. |
| `T05_13_Resource_Capacity_Assessment.png` | Guest resource assessment: 4.2 GiB RAM, 2.0 GiB available, 63 GiB disk available. |
| `T05_14_Virtualisation_Provider_Assessment.png` | VMware guest; no Vagrant plugins installed. |
| `T05_15_TEST_Vagrant_Validation.png` | Windows TEST Vagrant validation successful. |
| `T05_16_Monitoring_Vagrant_Validation.png` | Windows Monitoring Vagrant validation successful. |
| `T05_17_Physical_Host_Resource_Assessment.png` | 15.71 GB total RAM, 2.69 GB free RAM, 198.12 GB free disk. |
| `T05_18_Final_VM_Inventory.png` | Three running VMs; TEST and Monitoring Vagrant states running. |

## Limitations
Both actual common baseline provisioning runs on TEST returned `ok=10 changed=0 unreachable=0 failed=0`. This demonstrates baseline idempotency, not a fresh rebuild or full four-server reproducibility. Operational local Vagrantfiles validated on Windows; repository Vagrantfile Ruby syntax passed. Existing service health was verified after provisioning, not after a fresh rebuild. An isolated rebuild was deferred as a precaution given limited physical host RAM. No production validation or GitHub upload is claimed.

## Missing originals
None.
