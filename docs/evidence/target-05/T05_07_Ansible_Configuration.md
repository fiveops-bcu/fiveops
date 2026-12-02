# T05_07 — VMware and version-controlled Ansible configuration

The recovered [local VMware configuration screenshot](T05_07_VMware_Configuration.png) shows local VMware Vagrant configuration/validation. This is corroborated by the [Target 05 README](https://github.com/fiveops-bcu/fiveops/blob/af5a5c48599a7dc73b83b7fc49dcd2feb207e449/docs/evidence/target-05/README.md).

Repository snapshot inspected: `af5a5c48599a7dc73b83b7fc49dcd2feb207e449`.

- [Vagrantfile](https://github.com/fiveops-bcu/fiveops/blob/af5a5c48599a7dc73b83b7fc49dcd2feb207e449/Vagrantfile) defines four VMs and uses `virtualbox` plus an `ansible_local` provisioner calling `ansible/playbooks/site.yml` with an inventory and an explicit public-key file variable.
- [site.yml](https://github.com/fiveops-bcu/fiveops/blob/af5a5c48599a7dc73b83b7fc49dcd2feb207e449/ansible/playbooks/site.yml) imports `common.yml`, `jenkins.yml`, and `agents.yml`.
- [common.yml](https://github.com/fiveops-bcu/fiveops/blob/af5a5c48599a7dc73b83b7fc49dcd2feb207e449/ansible/playbooks/common.yml) requires an approved public-key path, validates key format/fingerprint, installs Docker and SSH, enables Docker, creates the deploy user, and configures SSH key authorisation with modes 0700 and 0600.

The operational TEST and Monitoring VMs use separate local VMware Desktop Vagrantfiles, which the repository evidence says do not automatically execute Ansible provisioning. Separate Ansible runs on TEST were demonstrated. The configuration mismatch and complete rebuild from a single versioned VMware configuration remain unresolved. No full automatic VMware reprovisioning is claimed.
