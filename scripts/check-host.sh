#!/usr/bin/env bash
# FiveOps host check (read-only). Run on the Ubuntu VM that hosts Jenkins,
# the TEST app and monitoring:   bash scripts/check-host.sh
# It only reads versions and status; it installs and changes nothing.
# Exit code = number of FAIL lines (0 means ready).
set -u
FAILS=0
ok()   { printf '  [ OK ] %s\n' "$*"; }
warn() { printf '  [WARN] %s\n' "$*"; }
fail() { printf '  [FAIL] %s\n' "$*"; FAILS=$((FAILS + 1)); }
ver()  { "$@" 2>/dev/null | head -n 1; }
need() {  # need <label> <command> [version args...]
  local label=$1 cmd=$2; shift 2
  if command -v "$cmd" >/dev/null 2>&1; then ok "$label: $(ver "$cmd" "$@")"
  else fail "$label: '$cmd' not found"; fi
}
as_jenkins() { sudo -n -u jenkins bash -lc "$1" 2>/dev/null; }

echo "== OS"
if [ -r /etc/os-release ]; then . /etc/os-release; ok "$PRETTY_NAME ($(uname -m))"; fi
case "${VERSION_ID:-}" in 24.04) ;; *) warn "tested layout is Ubuntu 24.04";; esac

echo "== Tools on PATH (current user)"
need "git" git --version
need "python3" python3 --version
need "docker" docker --version
if docker compose version >/dev/null 2>&1; then ok "docker compose plugin: $(docker compose version --short)"
else fail "docker compose plugin missing (apt: docker-compose-v2 or docker-compose-plugin)"; fi
need "ansible-playbook" ansible-playbook --version
need "gitleaks" gitleaks version
need "bandit" bandit --version
need "trivy" trivy --version
need "ssh-keygen" ssh-keygen -V
command -v ansible-galaxy >/dev/null 2>&1 && {
  if ansible-galaxy collection list community.docker 2>/dev/null | grep -q community.docker; then
    ok "ansible collection community.docker: $(ansible-galaxy collection list community.docker 2>/dev/null | awk '/community.docker/{print $2; exit}')"
  else fail "ansible collection community.docker missing (ansible-galaxy collection install -r ansible/requirements.yml)"; fi
}

echo "== Docker daemon"
if docker info >/dev/null 2>&1; then ok "daemon reachable as $(id -un)"; else warn "daemon not reachable as $(id -un) (fine if only jenkins uses Docker)"; fi

echo "== Jenkins"
if systemctl is-active --quiet jenkins 2>/dev/null; then ok "jenkins service active"; else fail "jenkins service not active (systemctl status jenkins)"; fi
if id jenkins >/dev/null 2>&1; then
  if id -nG jenkins | tr ' ' '\n' | grep -qx docker; then ok "jenkins user is in the docker group"
  else fail "jenkins user is NOT in the docker group (sudo usermod -aG docker jenkins && sudo systemctl restart jenkins)"; fi
  if sudo -n true 2>/dev/null; then
    for t in docker gitleaks bandit trivy ansible-playbook; do
      p=$(as_jenkins "command -v $t") && ok "jenkins can run $t ($p)" || fail "jenkins cannot find $t on its PATH"
    done
    as_jenkins "docker info >/dev/null" && ok "jenkins can talk to the Docker daemon" || fail "jenkins cannot reach Docker (restart Jenkins after adding the group)"
    as_jenkins "ansible-galaxy collection list community.docker | grep -q community.docker" \
      && ok "jenkins has community.docker" || fail "jenkins user lacks community.docker (install as jenkins)"
    for f in test.ini test-secrets.yml; do
      if sudo -n test -s "/var/lib/jenkins/.config/fiveops/$f"; then ok "/var/lib/jenkins/.config/fiveops/$f present"
      else fail "/var/lib/jenkins/.config/fiveops/$f missing"; fi
    done
    if sudo -n head -c 14 /var/lib/jenkins/.config/fiveops/test-secrets.yml 2>/dev/null | grep -q '^\$ANSIBLE_VAULT'; then
      ok "test-secrets.yml is vault-encrypted"
    else warn "test-secrets.yml is not vault-encrypted (or unreadable)"; fi
    sudo -n test -s /var/lib/jenkins/.ssh/known_hosts && ok "jenkins known_hosts exists" \
      || warn "jenkins has no known_hosts; for a single host run: sudo -u jenkins sh -c 'mkdir -p ~/.ssh && ssh-keyscan -H 127.0.0.1 >> ~/.ssh/known_hosts'"
  else
    warn "skipping jenkins-user checks (needs passwordless sudo; re-run with: sudo -v && bash scripts/check-host.sh)"
  fi
else fail "no jenkins user"; fi
id deploy >/dev/null 2>&1 && ok "deploy user exists" || warn "deploy user missing (created by ansible/playbooks/common.yml)"

echo "== Ports (in use = something listens)"
for spec in 8080:Jenkins 8000:App 3000:Grafana 9090:Prometheus 9093:Alertmanager 9100:node_exporter 3100:Loki; do
  port=${spec%%:*}; name=${spec#*:}
  who=$(ss -ltnpH "sport = :$port" 2>/dev/null | head -n 1)
  if [ -n "$who" ]; then printf '  [INFO] %-5s %-13s in use: %s\n' "$port" "$name" "$(echo "$who" | awk '{print $4}')"
  else printf '  [INFO] %-5s %-13s free\n' "$port" "$name"; fi
done
echo "  (8080 should be Jenkins; 8000 the app once deployed; nothing else should hold these ports)"

echo "== Resources"
mem_gb=$(awk '/MemTotal/{printf "%.1f", $2/1048576}' /proc/meminfo)
avail_gb=$(awk '/MemAvailable/{printf "%.1f", $2/1048576}' /proc/meminfo)
cpus=$(nproc)
disk_gb=$(df -BG --output=avail / | tail -n 1 | tr -dc 0-9)
docker_gb=$(df -BG --output=avail /var/lib/docker 2>/dev/null | tail -n 1 | tr -dc 0-9)
awk -v m="$mem_gb" 'BEGIN{exit !(m>=8)}' && ok "RAM ${mem_gb} GB (available ${avail_gb} GB)" || warn "RAM ${mem_gb} GB; 8 GB recommended for Jenkins + app + monitoring (6 GB minimum)"
[ "$cpus" -ge 4 ] && ok "$cpus vCPU" || warn "$cpus vCPU; 4 recommended"
[ "${disk_gb:-0}" -ge 30 ] && ok "free disk on / ${disk_gb} GB" || warn "free disk on / ${disk_gb} GB; 30 GB+ recommended (images, Trivy DB, Jenkins builds)"
[ -n "${docker_gb:-}" ] && echo "  [INFO] free disk for /var/lib/docker ${docker_gb} GB"

echo "== Monitoring secrets (presence only, values never printed)"
for u in "$HOME" /var/lib/jenkins; do
  if sudo -n test -s "$u/.fiveops-secrets/discord_url" 2>/dev/null || test -s "$u/.fiveops-secrets/discord_url"; then
    ok "$u/.fiveops-secrets/discord_url present"
  fi
done
test -s "$HOME/.fiveops-secrets/discord_url" || warn "\$HOME/.fiveops-secrets/discord_url missing; without it Docker creates a directory and Alertmanager fails to start"

echo
if [ "$FAILS" -eq 0 ]; then echo "RESULT: ready (0 FAIL)"; else echo "RESULT: $FAILS FAIL line(s) above need fixing"; fi
exit "$FAILS"
