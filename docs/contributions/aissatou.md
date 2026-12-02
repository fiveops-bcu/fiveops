# FiveOps - Operations Engineer Contribution

**Name:** Aissatou Diallo

**Module:** CMP6237 - DevOps and Enterprise Automation

**Branch:** feature/operations-monitoring

## Role and Responsibilities

My role focuses on monitoring the Evolving Ltd
application, identifying service failures and
supporting recovery when deployments fail.

My assigned responsibilities include:

- Configuring Prometheus and Grafana.
- Configuring alert rules and Alertmanager.
- Centralising logs using Loki and Grafana Alloy.
- Developing and documenting rollback procedures.
- Planning PostgreSQL backup and recovery tests.
- Configuring scheduled shutdowns for idle resources.
- Recording monitoring and recovery test results.

## Progress - 23 November 2026

- Joined the FiveOps GitHub organisation.
- Cloned the team repository.
- Configured my Git identity.
- Created the operations monitoring branch.
- Prepared the initial monitoring configuration.

## Progress - 26 November 2026

### Completed

- Developed the Ansible Node Exporter installation playbook.
- Configured Prometheus server monitoring.
- Configured Blackbox Exporter application health checks.
- Created server and application failure alert rules.
- Configured Alertmanager for alert management.
- Created a Docker Compose monitoring stack.
- Configured Grafana dashboard provisioning.
- Validated the Grafana dashboard JSON syntax.
- Documented the rollback and recovery procedure.
- Created a monitoring and recovery test plan.
- Committed and pushed monitoring files to GitHub.
- Integrated the latest main branch changes locally.

### Pending

- Confirm monitoring VM access and permissions.
- Confirm application server IP addresses.
- Install and verify Node Exporter.
- Deploy and validate the monitoring stack.
- Test application failure detection and recovery.
- Verify automatic deployment rollback with the team.
- Complete centralised logging, database recovery
  testing and scheduled shutdown tasks.
- Record live testing evidence.

## Evidence

- Ansible playbook: ansible/playbooks/agents.yml
- Prometheus: monitoring/prometheus/prometheus.yml
- Alert rules: monitoring/prometheus/alerts.yml
- Blackbox Exporter: monitoring/blackbox/blackbox.yml
- Alertmanager: monitoring/alertmanager/alertmanager.yml
- Docker Compose: monitoring/docker-compose.yml
- Grafana dashboard: monitoring/grafana/dashboards/fiveops.json
- Rollback plan: docs/operations/rollback.md
- Test plan: docs/operations/monitoring-test-plan.md

## Progress - 27 November 2026

### Completed

- Established secure SSH access to the monitoring VM.
- Verified connectivity to the TEST application.
- Verified Node Exporter and Flask application metrics.
- Updated Prometheus targets for the TEST environment.
- Deployed the four monitoring containers using Docker Compose.
- Validated Prometheus and Alertmanager configurations.
- Confirmed all three Prometheus targets were UP.
- Verified live infrastructure and application metrics in Grafana.
- Confirmed Alertmanager accessibility.
- Investigated an unexpected application interruption.
- Confirmed Prometheus detected the failed health check.
- Recorded the interruption timestamps and alert state.
- Communicated the monitoring findings to Abdi.
- Captured screenshots for operational evaluation and Viva 2.
- Prepared evaluation results documentation for Targets 02, 07 and 08.
- Coordinated with team members regarding outstanding evaluation tasks.

### Outstanding Tasks as of 27 November 2026

- Configure and verify Discord notifications with Yasin.
- Complete three coordinated alert delivery tests.
- Complete three rollback drills with Abdi.
- Document PostgreSQL recovery results.
- Confirm the Jenkins idle shutdown and startup configuration.
- Verify scheduled shutdown following team approval.
- Deploy and verify centralised logging using Loki and Grafana Alloy.
- Finalise evaluation results and supporting evidence.

## Implementation Status as of 27 November 2026

The monitoring stack has been successfully deployed and
verified in the TEST environment. Prometheus, Grafana,
Alertmanager and Blackbox Exporter are operational.

Application and infrastructure metrics have been verified.
An unexpected application interruption was successfully
detected and documented.

Discord notification delivery, controlled recovery tests,
database recovery and scheduled shutdown verification
remain pending team coordination.

Production monitoring remains outside the current
verification scope until infrastructure details are confirmed.

Additional evidence: docs/operations/evaluation-results.md

## Independent Peer Review - 27 November 2026

- Reviewed all seven documentation files in PR #44.
- Checked documentation consistency, risk management, release traceability and Viva 2 preparation.
- Provided written feedback on the latest monitoring progress.
- Highlighted the BCU DLP restriction affecting Teams notifications.
- Formally approved PR #44, which was subsequently merged into main.

Evidence: https://github.com/fiveops-bcu/fiveops/pull/44

## Centralised Logging Progress - 28 November 2026

- Created the Loki configuration for centralised log storage.
- Configured Grafana to use Loki as a data source.
- Prepared Grafana Alloy to collect TEST application container logs.
- Updated Docker Compose to include Loki and persistent log storage.
- Committed and pushed the logging configurations to GitHub.

Evidence: commit a306a91.

Live deployment, Alloy configuration validation and end-to-end
log collection verification remain pending VM availability
and authorised access to the TEST environment.

## Centralised Logging Update - 29 November 2026

- Reviewed feedback from Abdisalan regarding the live logging implementation.
- Confirmed that the original Loki and Alloy configurations were used as the basis for the deployed solution.
- Updated the centralised logging documentation to reflect the adapted infrastructure.
- Documented Alloy v1.22.0, file-based log collection and authenticated NGINX forwarding.
- Recorded successful application log delivery as confirmed by Abdisalan.
- Distinguished the original implementation from subsequent infrastructure adaptations.
- Reviewed and resolved merge conflicts to preserve monitoring configurations and team documentation.

Independent logging verification and final evidence collection
remain outstanding due to VM connectivity issues.

Evidence: docs/operations/centralised-logging.md

## Operational Evaluation Update - 29 November 2026

- Verified successful Alertmanager notification delivery to the approved Discord alerts channel at 14:46 UTC.
- Recorded the synthetic notification test and supporting screenshot.
- Updated the evaluation document with the rollback and PostgreSQL recovery results reported by Abdisalan.
- Documented the three reported rollback durations and compared them against the ten-minute recovery threshold.
- Distinguished completed notification verification from the outstanding controlled application failure tests.
- Created a draft pull request and requested peer review through GitHub.

### Outstanding Activities

- Complete three controlled alert delivery trials for Target 07.
- Verify alert resolution following application recovery.
- Obtain automated idle shutdown evidence for Target 08.
- Reconcile the final deployed logging configuration with the repository.
- Complete final documentation and pull request review.

Evidence: docs/operations/evaluation-results.md

## Final Evidence and Evaluation Update - 30 November 2026

- Reviewed the three controlled rollback drills using Jenkins execution logs.
- Confirmed drill durations of 15, 15 and 14 seconds.
- Verified Discord ApplicationDown firing and resolution notifications.
- Updated the monitoring test plan with observed functional results.
- Organised 46 screenshots covering initial implementation, monitoring, alerting, rollback, logging and individual contributions.
- Completed a retrospective peer review of PR #67.
- Confirmed that PR #60 and PR #64 were merged into main.

### Remaining Verification

- Reconcile exact alert delivery timings for Target 07.
- Incorporate verified shutdown and startup evidence for Target 08.
- Confirm isolated database restoration and post-restore application health.
- Complete independent application log verification.
- Review evidence for sensitive information before publication.

Evidence: [Operations and Monitoring evidence](../evidence/aissatou-operations/README.md)

## Final Operational Evidence Update - 1 December 2026

- Independently verified Grafana infrastructure and application monitoring.
- Successfully retrieved TEST application logs through Loki and verified service labels and severity levels.
- Organised Discord notification evidence for all three controlled alert trials.
- Calculated conservative notification delivery time bounds, with all three trials provisionally meeting the five-minute requirement.
- Consolidated scheduler execution records and application and database availability evidence supplied by Abdisalan.
- Recorded the historical PostgreSQL restoration results.
- Updated the operational evaluation document and organised evidence into the Target 07 and Target 08 directories.

The four original scheduler execution screenshots have been recovered and organised. The original failure screenshots for Trials 1 and 2 and PostgreSQL restoration screenshots remain outstanding. Recurring nightly shutdown has not been demonstrated. All verification was limited to the TEST environment.

Supporting evidence:

- [Target 07 evidence](../evidence/target-07/)
- [Target 08 evidence](../evidence/target-08/)

### Historical Monitoring Verification - 1 December 2026

- Independently retrieved historical Prometheus measurements for all three controlled application failure trials.
- Corroborated application failure and recovery using timestamped UTC measurements.
- Recovered alternative evidence for Trials 1 and 2 without repeating the experiments.
- Added three historical verification screenshots to the Target 07 evidence directory.
- Updated the operational evaluation document with verified results and evidence limitations.

Evidence: [Target 07 historical verification](../evidence/target-07/)
