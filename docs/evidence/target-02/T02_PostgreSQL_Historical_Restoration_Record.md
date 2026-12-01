# Target 02 — Historical PostgreSQL restoration record

Source: user-pasted terminal results in the FiveOps conversation on 27 November 2026 at 18:08:58 UTC and 18:12:02 UTC, retrieved from prior conversation context.

This is a structured extract of the recorded results, NOT the original verbatim terminal execution log or screenshot. The original screenshot/log file has not been located.

## Restoration results

- Backup: `/opt/fiveops/backups/sample-recovery-20261127_180829.dump`
- Separate verification database: `fiveops_recovery_verify_20261127_180829`
- Restoration duration: 874 ms
- Recovered customer records: 2
- Recovered ticket records: 3

## SHA-256 comparison

Recorded matching customer checksum:
`1d467e5c1aefc2eec5cb9e73f09b3b6c547fd5e489be1551eef06f8fa384239d`

Recorded matching ticket checksum:
`5089a528e37cce00d02b45be0d74ef404c0ce0aaa41748b5e24588777506fd99`

Both data integrity checks were reported as PASS in the original conversation.

The results above are historical, not a new test. The original full terminal transcript or screenshots are still needed if original execution evidence is mandatory. Search for `Step63_07_Populated_Database_Recovery.png` and `Step63_08_SHA256_Data_Integrity_Verification.png` (suggested screenshot filenames, not verified existing files).
