# Target 08 — historical Alloy/Loki terminal records

Source: recovered details of user-pasted terminal output in the previous conversation on 29 November 2026. This is an excerpt/summary, not a raw log export or a newly executed query.

Alloy shutdown: 19:34:45.422–19:34:45.613 UTC.
Alloy restart: 19:37:02.369875895 UTC, message “Alloy is starting”; file tailing resumed.

Loki application-log query for `/logs/application.log` returned six entries:

| UTC (29 Nov 2026) | Message excerpt |
|---|---|
| 19:34:45.464723469 | Worker exiting |
| 19:34:46.750573393 | Shutting down |
| 19:37:01.222374707 | Starting gunicorn |
| 19:37:01.224352511 | Listening at |
| 19:37:01.224897677 | Using worker |
| 19:37:01.233338039 | Booting worker |

A subsequent validation query returned one entry: `FIVEOPS-ALLOY-E2E-VERIFIED`; stream labels: `environment=test`, `filename=/logs/validation.log`, `service=fiveops-alloy-validation`.

These historical records support log collection after restart; retain the original output if it is available separately.
