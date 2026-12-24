# SPARQL query results

[Download the verified results](sparql-results.zip) · [Archive checksum](SHA256SUMS)

The ZIP contains one TSV per query and snapshot, including header-only files for queries with no answers. The paths identify the use case, drawing set and review state.

- `UC-xx/results/<set>-<state>/<query>.tsv` contains the query variables and all solution rows.
- `UC-xx/expected-results/queries.csv` lists the row count and SHA-256 digest for each TSV in that use case.

Rows are sorted bytewise after the header, with LF line endings and duplicates preserved. The files contain complete query outputs before any evaluation filters. Use the [reproduction guide](../docs/reproduction.md) to interpret counts. SHACL reports are separate from the SPARQL answers.

## Rebuild and check

Run the [standard verification command](../docs/reproduction.md#2-run-the-checks) from the repository root. After all checks pass, it automatically refreshes the ZIP and its checksum. Unlisted files from earlier runs are excluded. On the main branch, the [verification workflow](../.github/workflows/verify.yml) commits the refreshed files when their contents change. If a validation check fails, the last successful archive stays in place.

To check a downloaded copy, place the archive and checksum in the same directory and run this command there.

```sh
shasum -a 256 -c SHA256SUMS
```
