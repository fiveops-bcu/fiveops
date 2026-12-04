# Target 07 — controlled retest, 4 December 2026

Scope: TEST only; application version `64a5128` before testing. Platform execution: Abdisalan; independent monitoring and notification confirmation: Aissatou. This is a new measurement set, not a replacement of the November historical records.

## Method

PROD was suspended to free resources. TEST and Monitoring were restored. Three TEST containers and six monitoring containers were running; `/health` returned ok, all three Prometheus scrape targets were UP, and `probe_success=1`. Only `fiveops-app-1` was stopped and restarted during each trial. PostgreSQL, Alloy and monitoring were not deliberately stopped during the trials. UTC timestamps bracket the stop command; the earlier timestamp is used conservatively. Acceptance: every notification within 300 seconds.

| Trial | Stop initiated UTC | Stop complete UTC | Discord firing displayed | Delivery upper bound (s) | Restart complete UTC | Result |
|---|---|---|---|---:|---|---|
| 1 | 00:49:18.175 | 00:49:19.137 | 00:50 UTC | 101.825 | 00:55:14.907 | PASS |
| 2 | 01:09:59.422 | 01:10:00.145 | 01:11 UTC | 120.578 | 01:20:14.860 | PASS |
| 3 | 01:27:02.260 | 01:27:02.909 | 01:28 (UTC not explicitly confirmed) | 117.740 if UTC | 01:31:27.588 | Provisional PASS |

Upper bounds use the end of the displayed minute, not invented receipt seconds. Discord snowflake message creation times (UTC; not client receipt times): trial 1 firing `1578211938024955985` = 00:50:47.785 (89.610 s after initiation), resolved `1578213196664148021` = 00:55:47.868; trial 2 firing `1578217159748882524` = 01:11:32.741 (93.319 s), resolved `1578219550577533081` = 01:21:02.759; trial 3 resolved `1578222318935871569` = 01:32:02.787. Trial 3 firing ID is not supplied. Calculation: `(message_id >> 22) + 1420070400000` milliseconds since Unix epoch. Aissatou independently confirmed trial 2 probe failure, firing alert and notification. Trial 1 health and probe recovered and alerts cleared; trial 2 resolved notification received, but separate final health query output was not supplied before trial 3. Trial 3 final health ok, probe 1 and alerts empty. Trial 1 and 2 stop-to-restart intervals exceeded the planned five-minute outage window (355.770s and 614.715s); trial 3 was 264.679s. These are not alert delivery times. Do not claim a five-minute recovery requirement was tested. Final Target 07 sign-off remains with Aissatou and reviewer; obtain trial 3 firing UTC confirmation before recording unconditional PASS. No production test or Target 08 result claimed.

## Evidence index

- [01 Production Suspended](T07_R01_Production_Suspended.png) — original conversation screenshot image(20261204-003137).png.
- [02 Host RAM](T07_R02_Host_RAM.png) — original conversation screenshot image(20261204-003252).png.
- [03 TEST Resume](T07_R03_TEST_Resume.png) — original conversation screenshot image(20261204-003436).png.
- [04 TEST Containers](T07_R04_TEST_Containers.png) — original conversation screenshot image(20261204-003538).png.
- [05 Monitoring Startup Blocker](T07_R05_Monitoring_Startup_Blocker.png) — original conversation screenshot image(20261204-003630).png.
- [06 Monitoring Startup](T07_R06_Monitoring_Startup.png) — original conversation screenshot image(20261204-003754).png.
- [07 Monitoring Containers](T07_R07_Monitoring_Containers.png) — original conversation screenshot image(20261204-003851).png.
- [08 Baseline Health Version](T07_R08_Baseline_Health_Version.png) — original conversation screenshot image(20261204-003952).png.
- [09 Prometheus Targets](T07_R09_Prometheus_Targets.png) — original conversation screenshot image(20261204-004104).png.
- [10 Probe Baseline](T07_R10_Probe_Baseline.png) — original conversation screenshot image(20261204-004156).png.
- [11 Trial1 Failure](T07_R11_Trial1_Failure.png) — original conversation screenshot image(20261204-005001).png.
- [12 Trial1 Aissatou Confirmation](T07_R12_Trial1_Aissatou_Confirmation.png) — original conversation screenshot image(20261204-010826).png.
- [13 Trial1 Restart](T07_R13_Trial1_Restart.png) — original conversation screenshot image(20261204-005541).png.
- [14 Trial1 Health](T07_R14_Trial1_Health.png) — original conversation screenshot image(20261204-005748).png.
- [15 Trial1 Probe](T07_R15_Trial1_Probe.png) — original conversation screenshot image(20261204-005916).png.
- [16 Trial1 Alert Clearance](T07_R16_Trial1_Alert_Clearance.png) — original conversation screenshot image(20261204-010037).png.
- [17 Trial2 Failure](T07_R17_Trial2_Failure.png) — original conversation screenshot image(20261204-011025).png.
- [18 Trial2 Aissatou Notification](T07_R18_Trial2_Aissatou_Notification.png) — original conversation screenshot image(20261204-011813).png.
- [19 Trial2 Independent Failure](T07_R19_Trial2_Independent_Failure.png) — original conversation screenshot image(20261204-011910).png.
- [20 Trial2 Restart](T07_R20_Trial2_Restart.png) — original conversation screenshot image(20261204-012035).png.
- [21 Trial2 Resolution](T07_R21_Trial2_Resolution.png) — original conversation screenshot image(20261204-012330).png.
- [22 Trial3 Failure](T07_R22_Trial3_Failure.png) — original conversation screenshot image(20261204-012721).png.
- [23 Trial3 Discord Firing](T07_R23_Trial3_Discord_Firing.png) — original conversation screenshot image(20261204-013154).png.
- [24 Trial3 Restart](T07_R24_Trial3_Restart.png) — original conversation screenshot image(20261204-013226).png.
- [25 Trial3 Discord Resolved](T07_R25_Trial3_Discord_Resolved.png) — original conversation screenshot image(20261204-013430).png.
- [26 Trial3 Health Probe](T07_R26_Trial3_Health_Probe.png) — original conversation screenshot image(20261204-013527).png.
- [27 Trial3 Resolution Confirmation](T07_R27_Trial3_Resolution_Confirmation.png) — original conversation screenshot image(20261204-013643).png.
- [28 Final Alert Clearance](T07_R28_Final_Alert_Clearance.png) — original conversation screenshot image(20261204-013732).png.
