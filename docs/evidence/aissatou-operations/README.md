# Operations and Monitoring evidence

Extracted from the individual screenshot collection. TEST environment only. Rollback execution was performed by Abdisalan; the operations engineer reviewed the results. Alert trial labels follow document sequence and should be reconciled with exact UTC timestamps before claiming timed passes.

| Evidence | Description |
|---|---|
| [01_Prometheus_Targets_UP.png](01_Prometheus_Targets_UP.png) | All three TEST scrape targets UP. |
| [02_Grafana_Application_Metrics.png](02_Grafana_Application_Metrics.png) | Application response time and Flask request rate. |
| [03_Flask_Metrics.png](03_Flask_Metrics.png) | Flask metrics and healthy endpoint response. |
| [04_Monitoring_Containers.png](04_Monitoring_Containers.png) | Running monitoring containers including Loki and proxy. |
| [05_Alertmanager_Baseline.png](05_Alertmanager_Baseline.png) | No active alert groups at baseline. |
| [06_Unexpected_Interruption.png](06_Unexpected_Interruption.png) | Historical probe failure and pending alert; not a timed trial. |
| [07_Discord_Receiver.png](07_Discord_Receiver.png) | Alertmanager readiness and Discord receiver configuration. |
| [08_Synthetic_Alert_Submission.png](08_Synthetic_Alert_Submission.png) | Synthetic notification submission; not a controlled failure trial. |
| [09_Alert_Trial1_Firing.png](09_Alert_Trial1_Firing.png) | ApplicationDown firing notification. |
| [10_Alert_Trial1_Resolved.png](10_Alert_Trial1_Resolved.png) | ApplicationDown resolved notification. |
| [11_Alert_Trial2_Firing.png](11_Alert_Trial2_Firing.png) | Second firing notification in document sequence. |
| [12_Alert_Trial2_Resolved.png](12_Alert_Trial2_Resolved.png) | Second resolved notification in document sequence. |
| [13_Alert_Trial3_Failure.png](13_Alert_Trial3_Failure.png) | TEST stop timestamp recorded by teammate. |
| [14_Alert_Trial3_Firing.png](14_Alert_Trial3_Firing.png) | Third firing notification in document sequence. |
| [15_Alert_Trial3_Resolved.png](15_Alert_Trial3_Resolved.png) | Third resolved notification in document sequence. |
| [16_Prometheus_Alert_Recovery.png](16_Prometheus_Alert_Recovery.png) | Alert rules inactive after recovery. |
| [17_Rollback_Drill1.png](17_Rollback_Drill1.png) | Jenkins recovery results, 15 seconds. |
| [18_Rollback_Drill2.png](18_Rollback_Drill2.png) | Jenkins recovery results, second drill. |
| [19_Rollback_Drill3.png](19_Rollback_Drill3.png) | Jenkins recovery results, third drill. |
| [20_Grafana_Loki_Connection.png](20_Grafana_Loki_Connection.png) | Grafana datasource connection successful; not proof of log ingestion alone. |
| [21_Loki_Version.png](21_Loki_Version.png) | Live Loki version and image inspection. |
| [22_Grafana_Implementation_Commit.png](22_Grafana_Implementation_Commit.png) | Individual dashboard implementation commit. |
| [23_Flask_Scrape_Commit.png](23_Flask_Scrape_Commit.png) | Individual Flask scrape configuration commit. |
| [24_Peer_Review_PR44.png](24_Peer_Review_PR44.png) | Peer review and approval. |
| [25_Merged_PR60.png](25_Merged_PR60.png) | Merged operational documentation pull request. |
| [26_PR64_Submission.png](26_PR64_Submission.png) | PR64 submission screenshot; merge confirmed separately in repository. |

## Outstanding checks

- Confirm exact failure and notification timestamps for each controlled alert trial.
- Add actual shutdown/startup execution and VM power-state evidence when verified.
- Add isolated database restoration and post-restore application health evidence.
- Add Grafana application log query and full infrastructure dashboard if available.
- Review all screenshots for internal addresses, personal details and secrets before committing.

## Early Project Evidence

- [Early implementation and verification index](EARLY_EVIDENCE_INDEX.md)
- [Initial implementation screenshots](early-implementation/)
- [Early verification screenshots](early-verification/)

The evidence collection contains 46 screenshots covering initial implementation through operational evaluation.
