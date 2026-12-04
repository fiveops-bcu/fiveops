# T08 – Independent monitoring verification

**Contributor:** Aissatou Diallo – Quality and Security Engineer

**Test date:** 4 December 2026 (UTC)

I independently observed the TEST environment before, during and after the scheduled shutdown test using Prometheus, Alertmanager, Grafana, Discord and terminal checks.

- Baseline: application health and three Prometheus targets checked; alerts inactive.
- Outage: ServerDown and ApplicationDown alerts progressed to firing; Discord notifications received; Grafana server availability and application health displayed 0.
- Recovery: Discord resolved notifications received; Grafana availability and health returned to 1; Prometheus targets returned to UP and alerts became inactive; Alertmanager showed no active groups.
- Final terminal checks recorded application health, probe success and version b9327a4.

The screenshots document independent monitoring verification, not authorship of the Jenkins shutdown automation or VM restart. Abdi performed the platform-side shutdown and manual VM restart; his evidence is maintained separately in the existing T08 retest folder. This test does not demonstrate automated VM restart or rollback.
