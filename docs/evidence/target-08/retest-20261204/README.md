# Target 08 — Controlled idle-shutdown retest, 4 December 2026

## Scope and result

**Live idle-shutdown and recovery demonstration: PASS. Overall Target 08: partially verified.** This dated update supplements, rather than replaces, the 29 November accelerated Windows scheduler demonstration. It records actual execution of the version-controlled Jenkins/Ansible implementation on TEST, not production.

Acceptance criterion: TEST switches off on the agreed nightly schedule; scheduler history and power state are required (see [evaluation](../../../evaluation.md) and [shutdown procedure](../../../operations/idle-shutdown.md)).

## Measurements (UTC, 4 December 2026)

| Event | Evidence/result |
|---|---|
| Jenkins Build #2 | FAILURE: `DRY_RUN: unbound variable`; no Ansible shutdown reached. |
| Jenkins Build #3, 03:31:49 | DRY-RUN; host fiveops-test; local hour 03; users=0; load5=0.08; WOULD-SHUTDOWN. |
| Build #3 recap | ok=9, changed=1, unreachable=0, failed=0, skipped=1; SUCCESS. Power-off skipped. |
| Post dry-run health | OK; probe_success=1. |
| Jenkins Build #4, 03:41:26 | LIVE; host fiveops-test; local hour 03; users=0; load5=0.22; SHUTDOWN. |
| Build #4 recap | ok=10, changed=2, unreachable=0, failed=0, skipped=0; SUCCESS. Schedule power-off task changed. |
| Power state | Initial check running; subsequent Vagrant status confirms powered off. Exact power-off time not recorded. |
| Restart | Manual `vagrant up 60228d7`; machine booted and ready; no reprovisioning. |
| Service recovery | App, PostgreSQL (healthy) and Alloy running without manual container starts; health OK; version b9327a4. |
| Monitoring recovery | Three targets UP; probe_success=1; active alerts empty. |
| Persistent log | Both 03:31:49 and 03:41:26 decisions retained after restart. |
| Nightly trigger | `TZ=Europe/London`, `H 20 * * *`; Jenkins shows next run 4 December at 20:58 GMT. |

## Contributions and approval

Abdisalan (Platform Engineer): audited Windows task actions and triggers, configured the existing fiveops-idle Jenkins job to retrieve the repository pipeline from main, recovered from initial parameter-registration failure by selecting DRY_RUN for Build #3, executed approved live Build #4, verified VM power state, manually restored TEST, verified container/application/monitoring recovery and persistent audit log, and consolidated evidence.

Aissatou (Operations Engineer and Target 08 owner): independently monitored the dry-run, outage and recovery; confirmed outage evidence collected and reported that her verification results matched Abdisalan's. Her original monitoring/Discord screenshots and formal sign-off are to be linked separately. Team approval was reported by Abdisalan before the live test; retain the original approval record and agreed schedule in the decision log before enabling recurring live operation.

## Limitations and follow-up

- Builds #3 and #4 were manually initiated. The Jenkins cron trigger is configured, but three actual nightly dry-run records and recurring live execution remain outstanding; retain DRY_RUN=true until the documented prerequisites are met. Scheduled dry runs are expected 4–6 December at 20:58 UK time if the host, Jenkins and TEST are available.
- The first-build missing-parameter failure is retained; a robust default for an unset DRY_RUN remains a potential follow-up code fix, not implemented in this documentation update.
- The earlier Windows tasks used direct vmrun actions, not idle detection. No recurring startup is demonstrated here; startup was manual, and the containers recovered automatically.
- Target 07 used version 64a5128; Target 08 post-startup verification returned b9327a4. Build #56 at 02:19 checked out b9327a4, published it at 02:21:15 and began TEST deployment at 02:21:17, before shutdown. Deployment completion/version verification console excerpt and an immediate pre-shutdown version measurement are not included; do not claim exact version continuity as conclusively proven.
- Exact VM power-off and application recovery durations are not measured. Production was outside the scope of this test and was reported suspended.
- No Jenkinsfile, Ansible playbook, VM configuration or application code is changed by this evidence update.

## Evidence index

| Screenshot | Description |
|---|---|
| [T08_R01_Existing_Scheduled_Tasks.png](T08_R01_Existing_Scheduled_Tasks.png) | Existing Windows test tasks listed as Ready. |
| [T08_R02_Scheduler_Trigger_Audit.png](T08_R02_Scheduler_Trigger_Audit.png) | Historical time triggers on 29 November; recurrence not established. |
| [T08_R03_Scheduler_Action_Audit.png](T08_R03_Scheduler_Action_Audit.png) | Direct vmrun TEST stop/start actions; no idle check in the actions. |
| [T08_R04_Jenkins_Idle_Shutdown_Job.png](T08_R04_Jenkins_Idle_Shutdown_Job.png) | Existing fiveops-idle job and prior build #1. |
| [T08_R05_Existing_Pipeline_Configuration.png](T08_R05_Existing_Pipeline_Configuration.png) | Original inline preparation pipeline, execution authorisation false. |
| [T08_R06A_SCM_Repository.png](T08_R06A_SCM_Repository.png) | SCM repository URL and available masked credential entries. |
| [T08_R06_Version_Controlled_Pipeline.png](T08_R06_Version_Controlled_Pipeline.png) | SCM main branch, idle-shutdown Jenkinsfile and checkout credential. |
| [T08_R06B_Saved_Job.png](T08_R06B_Saved_Job.png) | Job dashboard after saving SCM configuration. |
| [T08_R07A_Dry_Run_Parameter_Error.png](T08_R07A_Dry_Run_Parameter_Error.png) | Build #2 failed with DRY_RUN unbound; no Ansible shutdown reached. |
| [T08_R07B_Successful_Jenkins_Dry_Run.png](T08_R07B_Successful_Jenkins_Dry_Run.png) | Build #3 SUCCESS, WOULD-SHUTDOWN, power-off skipped. |
| [T08_R08_Dry_Run_Service_Verification.png](T08_R08_Dry_Run_Service_Verification.png) | Health OK and probe_success 1 after dry run. |
| [T08_R09_Server_Shutdown_Decision_Log.png](T08_R09_Server_Shutdown_Decision_Log.png) | Persistent dry-run decision on TEST. |
| [T08_R10_Live_Jenkins_Shutdown.png](T08_R10_Live_Jenkins_Shutdown.png) | Build #4 SUCCESS, live SHUTDOWN decision and scheduled power-off task. |
| [T08_R11A_Pre_Poweroff_State.png](T08_R11A_Pre_Poweroff_State.png) | Initial power-state check still running during shutdown delay. |
| [T08_R11_Automated_Shutdown_Power_State.png](T08_R11_Automated_Shutdown_Power_State.png) | Vagrant confirms TEST powered off. |
| [T08_R12_TEST_VM_Startup.png](T08_R12_TEST_VM_Startup.png) | Manual Vagrant up restores existing VM without reprovisioning. |
| [T08_R13_Automatic_Container_Recovery.png](T08_R13_Automatic_Container_Recovery.png) | Application, database and Alloy running after startup. |
| [T08_R14_Application_Health_Recovery.png](T08_R14_Application_Health_Recovery.png) | Health OK and version b9327a4 after recovery. |
| [T08_R15_Prometheus_Final_Recovery.png](T08_R15_Prometheus_Final_Recovery.png) | Three up targets, probe_success 1 and empty active alerts. |
| [T08_R16_Persistent_Shutdown_Audit_Log.png](T08_R16_Persistent_Shutdown_Audit_Log.png) | Dry-run and live decisions retained after restart. |
| [T08_R16A_Build56_History.png](T08_R16A_Build56_History.png) | Latest successful main build #56 started 02:19. |
| [T08_R16B_Build56_Source_Version.png](T08_R16B_Build56_Source_Version.png) | Build #56 checked out b9327a4. |
| [T08_R16C_Build56_Image_Publication.png](T08_R16C_Build56_Image_Publication.png) | Build #56 published b9327a4 and initiated TEST deployment. |
| [T08_R17_Recurring_Jenkins_Schedule.png](T08_R17_Recurring_Jenkins_Schedule.png) | Daily cron enabled; next run 4 December 20:58 GMT. |

All included PNGs are unchanged copies of the supplied screenshots. SHA256SUMS.txt covers the screenshots and this README.
