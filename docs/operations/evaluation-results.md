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

## Final Centralised Logging Verification - 1 December 2026

- Aissatou independently accessed Grafana through an SSH tunnel.
- Loki successfully returned TEST application logs using the selector `{environment="test",service="fiveops-app"}`.
- Three log entries were retrieved, including two informational events and one critical worker timeout event.
- Application log timestamps, severity levels and service labels were verified.
- All six monitoring containers were running.
- The TEST application returned a healthy status.
- All three Prometheus scrape targets returned a value of 1.
- Centralised application log retrieval and label verification: PASS.
- Verification was limited to the TEST environment.

The original logging configuration was prepared by Aissatou and adapted to the live infrastructure by Abdisalan.

## Target 08 Final Execution Evidence - 1 December 2026

- Execution evidence supplied by Abdisalan.
- Scheduled shutdown and startup tested on 29 November 2026.
- TEST VM running before the scheduled test.
- Automated shutdown executed at 19:34:41.
- Automated startup executed at 19:36:41.
- Both scheduler execution results returned code 0.
- TEST VM running following startup.
- Accelerated scheduled execution test: PASS.

Limitation: recurring nightly schedule activation has not been demonstrated. Target 08 remains partially verified against the original acceptance criterion.

## Target 07 Final Timing Evaluation - 1 December 2026

Three controlled application failure trials were conducted on 29 November 2026.

| Trial | Failure UTC | Discord notification | Upper delivery time bound | Result |
|---|---|---|---|---|
| 1 | 17:30:48.745 | 17:32 | 2m 12s | Provisional PASS |
| 2 | 17:54:28.296 | 17:56 | 2m 32s | Provisional PASS |
| 3 | 18:09:41.589 | 18:11 | 2m 19s | Provisional PASS |

Abdisalan controlled the application failures and supplied the failure timestamps. Aissatou monitored and captured the Discord notifications.

All three notifications were delivered within five minutes, assuming Discord displayed UTC.

Notification screenshots display minute-level precision. Exact delivery durations cannot therefore be claimed.

The original failure screenshots for Trials 1 and 2 remain to be located. Their timestamps were supplied in the team conversation.

Verification was limited to TEST.

## Final Supporting Evidence

- [Target 07 - Alert timing, notifications and monitoring evidence](../evidence/target-07/)
- [Target 08 - Scheduler execution and service availability evidence](../evidence/target-08/)

The original scheduler execution screenshots have been recovered and added to the Target 08 evidence directory. The historical PostgreSQL restoration record remains supporting documentation because its original execution screenshots have not been located.

## Target 07 Historical Corroboration - 1 December 2026

Historical Prometheus application health measurements were independently retrieved by Aissatou from the monitoring VM using the Prometheus query_range API at 15-second intervals.

All timestamps below are UTC on 29 November 2026.

| Trial | First failed reading | First recovered reading | Corroboration |
|---|---|---|---|
| 1 | 17:31:00 | 17:34:15 | PASS |
| 2 | 17:54:45 | 17:58:00 | PASS |
| 3 | 18:10:00 | 18:12:30 | PASS |

All three historical records corroborate application failure and subsequent recovery. Combined with the recorded failure timestamps and Discord notifications, they support the provisional five-minute alert delivery results.

The historical measurements do not establish exact failure or notification timestamps. Original failure screenshots for Trials 1 and 2 remain unavailable, but alternative historical evidence has been recovered. No experiments were repeated.

Supporting evidence:

- [Trial 1 historical verification](../evidence/target-07/T07_10_Trial1_Prometheus_Historical_Verification.png)
- [Trial 2 historical verification](../evidence/target-07/T07_11_Trial2_Prometheus_Historical_Verification.png)
- [Trial 3 historical verification](../evidence/target-07/T07_12_Trial3_Prometheus_Historical_Verification.png)

## Final PostgreSQL Supporting Evidence - 1 December 2026

The historical execution record supplied by Abdisalan has been organised under Target 02.

The record reports successful PostgreSQL restoration in 874 milliseconds and successful SHA-256 data integrity verification for customer and ticket records.

The original terminal output and screenshots remain unavailable. Therefore, these results are reported as historical supporting evidence rather than independently verified restoration results. Post-restoration application health remains unconfirmed.

The team leader confirmed that missing original screenshots should not delay final submission where supporting execution records are available.

Evidence: [PostgreSQL historical restoration record](../evidence/target-02/T02_PostgreSQL_Historical_Restoration_Record.md)

## Target 07 Controlled Retest - 4 December 2026

A coordinated retest was conducted by Abdisalan (Platform Engineer)
and Aissatou (Operations Engineer) to strengthen the previous
Target 07 evidence.

The TEST application was running version 64a5128.

| Trial | Failure initiated (UTC) | Discord firing (UTC) | Upper bound | Result |
|---|---|---|---|---|
| 1 | 00:49:18.175 | 00:50 | 101.825 seconds | PASS |
| 2 | 01:09:59.422 | 01:11 | 120.578 seconds | PASS |
| 3 | 01:27:02.260 | 01:28 | 117.740 seconds | Provisional PASS |

All three firing notifications were observed within the
300-second threshold, subject to final UTC confirmation for Trial 3.

Abdisalan prepared the infrastructure, controlled the application
failures, recorded UTC timestamps and restored the application.

Aissatou independently monitored Prometheus, Alertmanager and
Discord notification delivery and resolution.

Final verification confirmed:
- Application health returned to normal.
- Prometheus probe_success returned 1.
- No active Prometheus alerts remained.
- Production was isolated from the experiment.
- All 28 evidence screenshots passed SHA-256 verification.

Limitations:
- Discord minute-level timestamps provide conservative timing bounds.
- Trial 3 firing timestamp requires final UTC confirmation.
- Trials 1 and 2 exceeded the planned outage window before restoration.
- Testing was limited to TEST.

Evidence: [Target 07 controlled retest](../evidence/target-07/retest-20261204/README.md).

The previous November evaluation is retained for historical traceability.

## Target 08 - Live Idle Shutdown Retest, 4 December 2026

Abdisalan and Aissatou conducted a coordinated live
idle-shutdown and recovery demonstration.

### Improvements over the November demonstration

- Replaced the preparation-only Jenkins job configuration
  with the version-controlled idle-shutdown pipeline.
- Verified automated idle-condition evaluation.
- Resolved the initial DRY_RUN parameter execution error.
- Successfully executed dry-run and live shutdown builds.
- Verified actual TEST VM power-off.
- Verified automatic container recovery after VM startup.
- Confirmed persistent shutdown audit records.
- Confirmed recurring nightly Jenkins trigger configuration.

### Execution results

| Verification | Result |
|---|---|
| Jenkins Build 3 - Dry run | PASS |
| Dry-run load average | 0.08 |
| Jenkins Build 4 - Live shutdown | PASS |
| Live shutdown decision UTC | 03:41:26 |
| Live-run load average | 0.22 |
| Logged-in users | 0 |
| Actual TEST VM power-off | PASS |
| Manual VM startup | PASS |
| Automatic container recovery | PASS |
| Application health | PASS |
| Prometheus recovery | PASS |
| Persistent audit log | PASS |
| Nightly trigger configuration | 20:58 Europe/London |

Abdisalan configured Jenkins, executed the shutdown,
verified VM power state and restored TEST availability.

Aissatou independently verified monitoring behaviour,
service availability and recovery.

The recovered application version was b9327a4.
Build 56 source checkout and image publication were verified
before shutdown. Final pre-shutdown deployment confirmation
remains outstanding.

### Remaining limitations

- Three actual nightly dry-run executions remain outstanding.
- Recurring live shutdown activation remains outstanding.
- VM startup was manually initiated through Vagrant.
- Team approval was reported; supporting approval records
  should be retained.

Result: Live shutdown and recovery demonstration PASS.
Full recurring nightly acceptance remains partially verified.

Evidence: [Target 08 December retest](../evidence/target-08/retest-20261204/README.md).

All 24 screenshots and the README passed SHA-256 verification.
Previous November evidence is preserved.
