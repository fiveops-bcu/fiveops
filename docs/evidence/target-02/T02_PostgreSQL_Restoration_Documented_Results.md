# FiveOps — Target 02: Retrieved PostgreSQL restoration evidence

Test date: 27 November 2026. Retrieved from historical user-submitted results and existing GitHub documentation on 1 December 2026. No new restoration was executed.

## 1. Recorded execution output (exact excerpts from GitHub)

Source: [Platform Engineer contribution record, lines 175–203](https://github.com/fiveops-bcu/fiveops/blob/af5a5c48599a7dc73b83b7fc49dcd2feb207e449/docs/contributions/abdisalan.md#L175-L203).

```text
RESTORATION SUCCESSFUL
Recovery duration: 874 milliseconds
```

The contribution record states that two fictional customer records and three fictional support tickets were recovered, customer-ticket relationships were preserved, database constraints were restored, live database record counts remained unchanged and both temporary recovery databases were removed.

Recorded SHA-256 integrity verification output:

```text
TABLE: customer
DATA INTEGRITY: PASS

TABLE: ticket
DATA INTEGRITY: PASS

ALL TABLE DATA INTEGRITY CHECKS PASSED
```


## Supporting documentation and limitations


- [Operations rollback and PostgreSQL recovery, lines 147–159](https://github.com/fiveops-bcu/fiveops/blob/af5a5c48599a7dc73b83b7fc49dcd2feb207e449/docs/operations/rollback.md#L147-L159): confirms a successful logical restoration on 27 November using a synthetic dataset, 874 ms duration and matching SHA-256 comparisons. It distinguishes database recovery from application rollback timing.
- [Operations evaluation results, lines 35–39](https://github.com/fiveops-bcu/fiveops/blob/af5a5c48599a7dc73b83b7fc49dcd2feb207e449/docs/operations/evaluation-results.md#L35-L39): records restoration PASS (874 ms) and matching hashes. At the inspected commit, its application-health field was still marked Pending; the historical conversation reports health OK, but the original post-restoration health screenshot was not retrieved.

## 4. Evidence limitation

The original full terminal log and original restoration screenshots were not located in the accessible conversation files, local evidence archives, or title searches of the file library. A default-branch GitHub search for Step63 returned no matches. The exact GitHub excerpts above are existing documented output, not a newly generated terminal log. The checksum values come from historical conversation extracts, not the inspected GitHub excerpt. The following screenshot names are historical references; the files themselves remain unavailable:

- `Step63_07_Populated_Database_Recovery.png`
- `Step63_08_SHA256_Data_Integrity_Verification.png`
- `Step63_09_Recovery_Cleanup_And_Final_Health.png`

The 874 ms measurement applies only to the small synthetic dataset used in this test. It is not a production-scale recovery time guarantee.
