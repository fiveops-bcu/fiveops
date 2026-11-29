# Host setup: one Ubuntu VM for Jenkins, TEST and monitoring

Layout agreed on 29 Nov 2026: a single Ubuntu 24.04 VM runs Jenkins, the
TEST deployment of the app and the monitoring stack. The tools are already
installed, so this page **checks** them rather than installing them
(install commands are in the appendix as a fallback).

## 1. Check the VM (read-only)

```bash
git clone https://github.com/fiveops-bcu/fiveops.git
cd fiveops
sudo -v                      # lets the script read jenkins-only files
bash scripts/check-host.sh   # exit code = number of FAIL lines
```

It reports: Jenkins service active, `jenkins` in the `docker` group,
Docker + Compose plugin (2.24 or newer), Ansible + `community.docker`,
Gitleaks, Bandit, Trivy, Python 3, the Jenkins-side inventory and vaulted
secrets file, port usage, RAM, CPU and disk. Fix every `[FAIL]` first.

### Resources

| | Minimum | Recommended |
| --- | --- | --- |
| RAM | 6 GB | 8 GB |
| vCPU | 2 | 4 |
| Free disk | 20 GB | 30 GB+ (images, Trivy DB, Jenkins builds, Postgres, Prometheus) |

### Port plan (no clashes)

| Port | Service | Bound to |
| --- | --- | --- |
| 8080 | Jenkins | host |
| 8000 | FiveOps app (deploy.yml) | 0.0.0.0 |
| 3000 | Grafana | 127.0.0.1 |
| 9090 | Prometheus | 127.0.0.1 |
| 9093 | Alertmanager | 127.0.0.1 |
| 9100 | node exporter (agents.yml) | host |
| 9115 | blackbox exporter | Docker network only |
| 3100 | Loki (if run on this VM) | per centralised-logging.md |

The test Postgres (docker-compose.test.yml) and the deployed Postgres
publish no ports.

## 2. Secrets and credentials that must exist (names only)

Jenkins credentials (Manage Jenkins → Credentials):

| ID | Type | Used by |
| --- | --- | --- |
| `ghcr-push` | Username + token | Publish to GHCR |
| `fiveops-test-ssh` | SSH private key (user `deploy`) | TEST deploy, idle shutdown |
| `fiveops-test-vault-password` | Secret text | TEST deploy |
| `fiveops-test-sudo-password` | Secret text | TEST deploy, idle shutdown |
| `fiveops-prod-ssh`, `fiveops-prod-vault-password`, `fiveops-prod-sudo-password` | as above | PROD (only if `ENABLE_PRODUCTION_DEPLOY`) |
| GitHub access for the multibranch job / status checks | per job config | Checkout, PR status |

Files on the VM, owned by `jenkins`, mode 600:

| Path | Content |
| --- | --- |
| `/var/lib/jenkins/.config/fiveops/test.ini` | copy of `ansible/inventory/single-host/hosts.ini` |
| `/var/lib/jenkins/.config/fiveops/test-secrets.yml` | **vault-encrypted**; keys from `ansible/examples/secrets.example.yml`: `db_password`, `app_secret_key` (32+ chars), `app_admin_username` (optional), `app_admin_password` (8+ chars), optional `ghcr_read_username` / `ghcr_read_token` |
| `/var/lib/jenkins/.ssh/known_hosts` | must contain 127.0.0.1 (`ssh-keyscan -H 127.0.0.1`) |
| `~/.fiveops-secrets/discord_url` (user running monitoring compose) | Discord webhook URL, one line. Never commit it. |

`deploy.yml` stops with a readable message if any login secret is missing.

## 3. Order to run things

1. `bash scripts/check-host.sh` until 0 FAIL.
2. Baseline (once): `ansible-playbook -i ansible/inventory/single-host/hosts.ini ansible/playbooks/common.yml --limit test -u <admin> -K -e deploy_public_key_file=/abs/path/fiveops_test_deploy.pub`
   (creates `deploy`, authorises the Jenkins TEST key). Then `ansible/playbooks/agents.yml` for node exporter.
3. Jenkins side: `ansible-galaxy collection install -r ansible/requirements.yml` **as the jenkins user**; create `test.ini`, `test-secrets.yml`
   (`sudo -u jenkins ansible-vault create ...`), and `known_hosts`.
4. Run the `FiveOps-Pipeline` job on `main`: Gitleaks → tests in Docker Compose → Bandit → image → Trivy → GHCR → TEST deploy (health, version, 401 login guard, rollback on failure).
5. Open `http://<vm>:8000/` and sign in as the seeded admin. Change the password.
6. Monitoring: `cd monitoring && docker compose -f docker-compose.yml -f docker-compose.single-host.yml up -d`; Grafana on `http://127.0.0.1:3000` (set an admin password at first sign-in; the compose file sets none).
7. Optional: create the `FiveOps-Idle-Shutdown` job from `jenkins/idle-shutdown.Jenkinsfile` (dry run by default; see `idle-shutdown.md`).
   On a single VM, shutting down TEST also stops Jenkins and monitoring, so keep it in dry-run unless the team agrees.

## Appendix: install fallback (Ubuntu 24.04)

Only if `check-host.sh` reports something missing.

```bash
sudo apt-get update
sudo apt-get install -y docker.io docker-compose-v2 python3-venv pipx git
sudo usermod -aG docker jenkins && sudo systemctl restart jenkins
sudo -u jenkins pipx install --include-deps ansible-core && sudo -u jenkins pipx inject ansible-core bandit
sudo -u jenkins ~jenkins/.local/bin/ansible-galaxy collection install -r ansible/requirements.yml
# Gitleaks (pipeline looks in /usr/local/bin)
curl -fsSL https://github.com/gitleaks/gitleaks/releases/download/v8.28.0/gitleaks_8.28.0_linux_x64.tar.gz | sudo tar -xz -C /usr/local/bin gitleaks
# Trivy
curl -sfL https://raw.githubusercontent.com/aquasecurity/trivy/main/contrib/install.sh | sudo sh -s -- -b /usr/local/bin
```
