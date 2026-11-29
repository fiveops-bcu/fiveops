# Centralised Logging

## Purpose

Centralised logging supports application troubleshooting, incident investigation and operational monitoring within the FiveOps TEST environment.

## Original Implementation

The initial logging configuration was developed using Grafana Loki and Grafana Alloy.

- Loki was configured to receive and store application logs.

- Grafana was configured to use Loki as a data source.

- Alloy v1.9.2 was configured to collect application container logs through the Docker socket.

- Docker Compose configurations were prepared to support deployment and persistent log storage.

The original configurations were committed to GitHub and used as the basis for the live implementation.

## Final Deployed Architecture

The original configuration was adapted by Abdisalan to meet the requirements of the live infrastructure.

The deployed implementation includes:

- Grafana Alloy v1.22.0.

- File-based application log collection.

- Authenticated NGINX forwarding between Alloy and Loki.

- Centralised application log storage using Loki.

- Grafana as the intended interface for viewing and querying logs.

## Security Considerations

- Restrict log collection to the authorised TEST environment.

- Use authenticated forwarding to protect log ingestion.

- Avoid publicly exposing the Loki endpoint.

- Store authentication credentials securely outside GitHub.

- Avoid collecting or exposing sensitive application data.

- Restrict access to authorised team members.

## Implementation Responsibilities

The initial Loki and Alloy configurations, Grafana data source configuration and logging documentation were developed by Aissatou.

Abdisalan adapted the original configuration to support the live infrastructure, including authenticated NGINX forwarding, file-based collection and the updated Alloy version.

## Verification Results

Abdisalan confirmed that the live logging implementation is operational and that application logs are successfully reaching Loki.

| ID | Test | Status |
|---|---|---|
| L01 | Validate Loki configuration | Detailed evidence pending |
| L02 | Validate Alloy configuration | Detailed evidence pending |
| L03 | Check Loki service | Operational, reported by Abdisalan |
| L04 | Check Alloy service | Operational, reported by Abdisalan |
| L05 | Verify log forwarding | Successful, reported by Abdisalan |
| L06 | Verify Grafana data source | Independent verification pending |
| L07 | Query TEST application logs in Grafana | Independent verification pending |
| L08 | Verify log labels | Pending verification |

## Evidence Requirements

- Loki and Alloy service status.

- Successful authenticated NGINX forwarding.

- Successful Grafana Loki data source connection.

- TEST application logs displayed in Grafana Explore.

- Verification timestamps and test outcomes.

- Redacted screenshots without sensitive information.

## Current Status

The centralised logging implementation has been deployed successfully, with application log delivery confirmed by Abdisalan.

Independent verification and final evidence collection remain outstanding due to monitoring VM connectivity issues.

The original GitHub configurations are retained as development records and do not fully represent the adapted live deployment. The final deployed configuration should be documented and reconciled with the repository following team review.

## Repository Configuration

The original Grafana Loki data source configuration has been
retained at monitoring/examples/loki-datasource.yml.

It is excluded from automatic Grafana provisioning because
the current repository configuration does not include an
active Loki service.

The original Loki and Alloy configurations are retained
as development records and should not be deployed over
the working live implementation without team approval.

The final live configuration requires reconciliation
with the repository following team review.

## Live Configuration Inspection - 29 November 2026

The deployed Loki configuration was inspected independently
on the monitoring VM.

| Configuration | Verified value |
|---|---|
| Loki version | 3.7.11 |
| Image reference | Immutable SHA-256 digest |
| Host configuration | /opt/fiveops-loki/loki-config.yaml |
| Container configuration | /etc/loki/config.yaml |
| Host storage | /opt/fiveops-loki/data |
| Container storage | /tmp/loki |
| HTTP port | 3100 |
| Replication factor | 1 |
| Index store | TSDB |
| Object storage | Filesystem |
| Schema | v13 |
| Index period | 24h |

The inspected settings retain the core storage architecture
of the original Loki configuration, with changes to the
software version and storage paths.

Access to the deployed Alloy configuration was restricted.
A sanitised copy was requested from Abdisalan for repository
reconciliation.

No running services or security permissions were modified.

Evidence: Aissatou_Loki_Deployed_Version.png
