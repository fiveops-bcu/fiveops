# Target 08 — Scheduler execution and VMware power state

The four enclosed original screenshots were inspected and show the following:
- `T08_01_VM_Running_Before_Test.png`: VMware lists three running VMs, including TEST.
- `T08_02_VM_Powered_Off.png`: VMware lists two running VMs; TEST is absent.
- `T08_03_Scheduler_Execution_Results.png`: Windows Task Scheduler reports `FiveOps-T08-Shutdown-Test` last run 29/11/2026 19:34:41, result 0; `FiveOps-T08-Startup-Test` last run 29/11/2026 19:36:41, result 0.
- `T08_04_VM_Restarted.png`: VMware lists three running VMs, including TEST.

These are original PowerShell screenshots of the scheduler execution results and VM power-state checks, not exported Windows Event Log files. They demonstrate the accelerated scheduled test; recurring nightly schedule activation is not established by these screenshots.

Only the requested scheduler and restoration records are included. Monitoring, application health, database availability and rollback screenshots are omitted as requested.
