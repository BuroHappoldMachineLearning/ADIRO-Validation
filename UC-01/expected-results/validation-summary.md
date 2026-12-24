# Validation results

ADIRO: adiro_drawing_metadata 10.1.0, adiro_provenance 3.0.2, adiro_geometry 3.1.4; checks 4.0.0 (<https://w3id.org/adiro/checks/4.0.0/>).

| Snapshot | Kind | Files | Fingerprint |
|---|---|---|---|
| before-review | adiro job | 1 | `935d5491317e734b` |
| after-review | adiro job | 1 | `2407851f82455634` |

## Queries

| CQ | Query | Source | SHA-256 |
|---|---|---|---|
| uc01-cq-3-5 | `checks:cq-3-5` | https://w3id.org/adiro/checks/4.0.0/queries/uc01/cq-3-5.rq | `e22827f917a26d43` |
| uc01-cq-3-6 | `checks:cq-3-6` | https://w3id.org/adiro/checks/4.0.0/queries/uc01/cq-3-6.rq | `19717ce0f32b21c0` |

## Competency queries

| CQ | Use case | Graph | Snapshot | Expected | Matched | Missing | Unexpected | Out of scope | Unlocated | Result |
|---|---|---|---|---|---|---|---|---|---|---|
| uc01-cq-3-5 | UC-01 | semantic | before-review | 34 | 34 | 0 | 5 | 2 | 0 | FAIL |
| uc01-cq-3-6 | UC-01 | provenance | before-review | 34 | 33 | 1 | 6 | 2 | 0 | FAIL |
| uc01-cq-3-5 | UC-01 | semantic | after-review | 34 | 34 | 0 | 0 | 2 | 0 | PASS |
| uc01-cq-3-6 | UC-01 | provenance | after-review | 34 | 34 | 0 | 0 | 2 | 0 | PASS |

## SHACL (ADIRO checks)

| Snapshot | Violations | Warnings |
|---|---|---|
| before-review | 0 | 370 |
| after-review | 0 | 370 |

## HermiT

| Snapshot | Consistent | OWL 2 DL | DL violations | Undeclared-term rows | Triples | Seconds |
|---|---|---|---|---|---|---|
| before-review | yes | NO | 660 | 1448 | 8403 | 4 |
| after-review | yes | NO | 670 | 1460 | 8762 | 4 |
