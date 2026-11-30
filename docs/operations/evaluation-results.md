# FiveOps Operational Evaluation Results

## Monitoring Verification

| Component | Result |
|---|---|
| Monitoring containers | Passed |
| Prometheus targets | All three UP |
| Grafana infrastructure metrics | Passed |
| Grafana application metrics | Passed |
| Alertmanager accessibility | Passed |
| Prometheus alert rules | Loaded successfully |
| Discord notification delivery | Passed - synthetic alert received at 14:46 UTC on 29 November 2026 |

## Target 07 - Alert Delivery Tests

Required: Each notification must arrive within five minutes.

| Trial | Failure time (UTC) | Discord notification time (UTC) | Elapsed time | Result |
|---|---|---|---|---|
| 1 | Pending | Pending | Pending | Pending |
| 2 | Pending | Pending | Pending | Pending |
| 3 | Pending | Pending | Pending | Pending |

## Target 02 - Rollback Tests

Required: Each rollback must complete within ten minutes.

| Trial | Original version | Restored version | Start time (UTC) | Recovery time (UTC) | Duration | Result |
|---|---|---|---|---|---|---|
| 1 | 55b27ab | 55b27ab | 21:26:04 | 21:26:19 | 15 seconds | PASS (verified) |
| 2 | 55b27ab | 55b27ab | 21:32:48 | 21:33:03 | 15 seconds | PASS (verified) |
| 3 | 55b27ab | 55b27ab | 21:35:50 | 21:36:04 | 14 seconds | PASS (verified) |

## PostgreSQL Recovery

- Restoration outcome: PASS - 874 milliseconds, reported by Abdisalan
- Application health: Pending
- Supporting evidence: Matching SHA-256 hashes confirmed for the restored synthetic dataset

## Target 08 - Automated Idle Shutdown

- Jenkins job: Pending confirmation
- Shutdown schedule: Pending
- Startup schedule: Pending
- Execution history: Pending
- VM power state verification: Pending

## Evaluation Summary

Live monitoring has been successfully verified.
Initial Discord notification delivery, rollback and database restoration have passed.
Controlled alert trials and scheduled shutdown verification remain pending.

## Unexpected Application Interruption - 27 November 2026

An unexpected application interruption was reported during
deployment verification.

- Failed health check observed: 17:51:45 UTC.
- Successful health check observed: 17:52:00 UTC.
- ApplicationDown alert entered the pending state.
- No firing alert was observed.
- All four monitoring containers remained running.
- Findings were communicated to Abdi.

The interruption appears to have been shorter than the
configured one-minute alert threshold. The exact outage
duration could not be established from the query intervals.

This incident demonstrates successful failure detection
but does not count towards the three Target 07 notification
trials because Teams notification delivery was not verified.

Evidence: Aissatou_Unexpected_Application_Interruption.png

## Teams Notification Configuration Restriction

On 27 November 2026, the Power Automate method was attempted following coordination with Yasin.

The Microsoft Teams connection was established successfully and the "Send webhook alerts to a channel" workflow was created.

However, the workflow was suspended because the university's Tenant-Wide-DLP policy restricts the TeamsWebhookRequestReceived API.

This organisational security restriction prevented the webhook notification integration from being completed.

The existing Prometheus, Grafana and Alertmanager monitoring services remain unchanged.

Discord was approved by the team lead as the alternative notification channel. Synthetic Discord notification delivery was successfully verified at 14:46 UTC on 29 November 2026. Target 07 alert-delivery testing remains pending.

## Centralised Logging Evaluation - 29 November 2026

- The original Loki and Alloy configurations were used as the basis for the live implementation.
- Abdisalan adapted the configuration to support authenticated NGINX forwarding, file-based log collection and Alloy v1.22.0.
- Successful application log delivery to Loki was confirmed by Abdisalan.
- Independent Grafana verification on 28 November 2026 confirmed retrieval of 20 application log entries and recent log forwarding.

Further details: docs/operations/centralised-logging.md

## Supporting Recovery Evidence

- Jenkins job: FiveOps-TEST-Rollback-Drill.
- Restored release: 55b27ab.
- Application health and database readiness were confirmed in the rollback evidence.
- Slowest recorded rollback: 15 seconds.
- All three reported rollback durations were below the ten-minute threshold.
- Rollback and database restoration were performed by Abdisalan.
- Exact rollback timestamps were independently verified on 29 November 2026 using Jenkins builds #1, #2 and #3 from 27 November 2026.
- Application health following the isolated database restoration remains unconfirmed.

## Discord Notification Verification - 29 November 2026

- Channel: Discord #alerts.
- Alert name: FiveOpsDiscordTest.
- Notification received: 14:46 UTC.
- Result: PASS.
- Test type: Synthetic notification.
- No actual service failure occurred.
- This test does not count towards the three Target 07 controlled alert trials.

Evidence: Aissatou_03_Alertmanager_Discord_Notification.png

## Target 08 Status Update - 29 November 2026

Arkadiusz confirmed that successful implementation and
testing of automated idle shutdown have not been verified.

The following evidence remains unavailable:

- Confirmed shutdown and startup schedule.
- Successful Jenkins execution records.
- VM power-state verification.

Shutdown and deployment activities will remain on hold
until the controlled alert tests have been coordinated.

Target 08 remains pending implementation confirmation
and verification. No successful outcome is claimed.

## Team Leader reconciliation — 29 November 2026

Target 08 implementation is now available through PR #65.
PR #66 documents Arkadiusz's successful preparation build.

The preparation job did not execute a VM shutdown
or startup.

The repository shutdown pipeline and the proposed
weekday schedule require reconciliation before activation.
Automatic VM startup is not yet demonstrated.

Target 07 remains partially verified.
Target 08 remains partially verified.
No live shutdown or timed alert pass is claimed.

## Operational Evidence Update - 30 November 2026

- Monitoring and application metrics were verified in TEST.
- Discord ApplicationDown firing and resolution notifications were observed.
- Target 07 remains partially verified until exact alert delivery timings are reconciled.
- All three rollback drills passed, with durations of 15, 15 and 14 seconds.
- Target 08 remains partially verified pending reconciliation of execution evidence.
- Production verification remains outside the tested scope.

Supporting evidence: [Operations and Monitoring screenshots](../evidence/aissatou-operations/README.md).
