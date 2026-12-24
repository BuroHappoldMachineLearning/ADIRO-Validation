# Reproduce UC-01 and UC-03

Run the commands from the repository root. To reproduce Drawing Reference Navigation (UC-DRN), start from the committed RDF snapshots. The checks require no drawing files, models or extraction services.

## 1. Prepare the environment

Use a Java 17 JDK with `java` on PATH, the [Apache Jena 5.6.0 binary distribution](https://archive.apache.org/dist/jena/binaries/), Git and [uv](https://docs.astral.sh/uv/). The script declares RDFLib 7.6.0 as its dependency. The tested Python version is 3.11. The first run may need network access for Python and dependencies.

The commands below use a POSIX shell. Select an unused sibling directory for the ontology checkout. If you already have an exact copy of the [pinned revision](https://github.com/BuroHappoldMachineLearning/ADIRO/tree/508af4da87fce5448a9fe16eef8b9ae47065f5ef), set `ADIRO_HOME` to its root instead of cloning it again.

```sh
git clone https://github.com/BuroHappoldMachineLearning/ADIRO.git ../adiro-validation-dependency
git -C ../adiro-validation-dependency checkout --detach 508af4da87fce5448a9fe16eef8b9ae47065f5ef
export ADIRO_HOME="$(cd ../adiro-validation-dependency && pwd)"
export JENA_HOME="/absolute/path/to/apache-jena-5.6.0"
```

On Windows, add `-c core.autocrlf=false` after `git clone`. Otherwise Git may convert the line endings and the checksums fail.

Replace the Jena path with the unpacked directory containing `lib/`. The Java query runner uses a maximum heap of 1,800 MiB.

## 2. Run the checks

```sh
uv run --python 3.11 scripts/verify.py
```

A successful run ends with `Verification of UC-01, UC-03 and the joined graphs passed.` The script exits with a nonzero status on a checksum mismatch, query execution error, changed result, SHACL violation or unexpected warning. It writes generated files to `UC-01/results/<set>-<state>/`, `UC-03/results/<set>-<state>/` and `integrated/results/<set>-<state>/`, which Git ignores. Existing outputs for the same snapshot and query are replaced.

| Check | Reference | Comparison |
| --- | --- | --- |
| Validation inputs | [SHA256SUMS](../SHA256SUMS) | File bytes, including line endings |
| Ontology and validator | [ADIRO.sha256](../scripts/ADIRO.sha256) | Six ontology modules, twelve shapes files and two validator source files |
| Query results | queries.csv of [UC-01](../UC-01/expected-results/queries.csv) and [UC-03](../UC-03/expected-results/queries.csv) | Row count and SHA-256 of each normalized TSV |
| SHACL | warnings.csv of [UC-01](../UC-01/expected-results/warnings.csv) and [UC-03](../UC-03/expected-results/warnings.csv) | Validator exit status and complete warning list per snapshot |
| UC-01 answers | [cq-comparison.csv](../UC-01/expected-results/cq-comparison.csv) | Matched, missing, unexpected and out-of-scope answers per CQ and state |

The [Java runner](../scripts/Check.java) starts a fresh Jena model for each Turtle snapshot, loads the six ontology modules and runs every SELECT query of the use case without entailment: 25 for UC-03, 27 for UC-01 and 8 for the [joined graphs](../integrated/README.md). For comparison the [verification script](../scripts/verify.py) keeps the TSV header first, sorts the remaining lines bytewise, preserves duplicates and terminates each line with LF. The human-readable CSV summaries use simplified cell values. Their file integrity is checked separately.

After all checks pass, the verifier automatically updates the [SPARQL results archive](../results/sparql-results.zip) and its [SHA-256 checksum](../results/SHA256SUMS). Each archived TSV uses the same normalisation as the query comparison. See the [archive guide](../results/README.md) for the directory structure and download check.

The pinned ADIRO validator runs the shapes on each snapshot with the Jena engine. Its output is saved as `shacl.txt` alongside the TSV files. Expected warnings are part of this dataset. A run with fewer warnings also requires review.

## 3. Reproduce Drawing Reference Navigation (UC-DRN) in Section 5.3

Use the TSV files generated in step 2. Keep each drawing set and review state separate until the aggregation step below. The [drawing-set and IRI mapping](data-sources.md#match-paper-identifiers-to-rdf-instances) explains the identifiers in the paper.

### Listing 1.3 · Target layouts on DS02 drawing M-1.1

[Listing 1.3](../UC-03/queries/listing-1.rq) extends [CQ 3.1](../UC-03/queries/3.1.rq). The listing retains individual symbols and exposes target details when available. The batch query returns distinct target layout IRIs for each source drawing number.

1. Open `UC-03/results/HOLABIRD-after/listing-1.tsv`. Match `?targetSheetNo` to `?drawingNo` in the paper. For example, symbol `t404` points to layout 2 on M-5.2, titled `CORRIDOR C130`.
2. Compare the rows with the HOLABIRD entries in [listing-1.csv](../UC-03/expected-results/listing-1.csv) for the same state. Both states give the same answers.
3. Count distinct symbols and target drawing numbers in the listing. Use the batch results for the layout count, since several symbols can point to one layout and a layout number can recur on different drawings.

```sh
for state in before after; do
    dir="UC-03/results/HOLABIRD-$state"
    echo "$state"
    awk -F '\t' 'NR > 1 { symbols[$1]++; if ($2 != "") drawings[$2]++ }
        END { for (s in symbols) ns++; for (d in drawings) nd++
              print ns, "symbols,", nd, "target drawings" }' "$dir/listing-1.tsv"
    awk -F '\t' '$1 == "\"M-1.1\"" { n++ }
        END { print n+0, "distinct target layouts" }' "$dir/3.1.tsv"
done
```

Expect **12 symbols, seven target drawings and 12 distinct target layouts** in each state.

### Listing 1.4 · Unresolved layout numbers across DS01–DS04

[Listing 1.4](../UC-03/queries/listing-2.rq) returns a row for each matching assertion. The `?number` IRI identifies one occurrence of a printed layout number. Keep both rows when a single occurrence has two candidate layouts. Compare the combined answers in each state with [listing-2.csv](../UC-03/expected-results/listing-2.csv).

```sh
for state in before after; do
    echo "$state"
    awk -F '\t' 'FNR > 1 {
        rows++
        refs[$1]++
        if ($4 ~ /#NotFound>$/) missing++
        if ($4 ~ /#Pending>$/) pending++
    } END {
        for (r in refs) n++
        print n+0, "references,", rows+0, "rows,", missing+0, "NotFound,", pending+0, "Pending"
    }' UC-03/results/*-"$state"/listing-2.tsv
done
```

| State | Distinct references | Rows | NotFound rows | Pending rows |
| --- | ---: | ---: | ---: | ---: |
| Before | 7 | 9 | 5 | 4 |
| After | 3 | 3 | 3 | 0 |

To follow the correction on M-4.2, compare the HOLABIRD files. Before review, `t268` has no candidate and `t459` has two. Correcting the number on layout `HOLABIRD/16/1` from 1 to 3 resolves these references and two others. The duplicate-number warning for M-4.2 disappears from `shacl.txt`. The three remaining rows are one in LCAD and two in UCCS.

The listing tests layout numbers only. To check whether any drawing numbers also lack a target, inspect `?drawing` in [CQ 4.3](../UC-03/queries/4.3.rq) and compare the `?reference` and `?number` pairs with [batch CQ 7.1](../UC-03/queries/7.1.rq). In these snapshots every returned drawing-number occurrence has a target drawing, and the unresolved pairs in CQ 7.1 match Listing 1.4.

If a checksum fails, check the revision, file path and line endings first. If a query differs, compare its generated TSV with the recorded row count and the relevant review record. Keep reference digests unchanged until a new baseline has been reviewed.

## 4. Check the summaries and automated run

The verifier recomputes [counts.csv](../UC-03/expected-results/counts.csv) from the generated query results and the matched SHACL warnings. It checks the four skipped entries explicitly. For both worked examples it parses the RDF terms in the generated TSV files and compares the CSV headers and every answer, including duplicate rows, across both states. A change in the number of distinct references can therefore be detected even if the row count stays the same.

For UC-01 the verifier reads the [plan](../UC-01/plan.json). It assigns each answer to its drawing set by PDF digest and page, keeps the pages in scope, and compares the set and page with the expected answers of each state. This step removes the DARR and UCCS cover sheets (PDF page 1), which the raw query results in `UC-01/results/` still contain: on DARR, CQ 3.5 and CQ 3.6 each return 35 rows, of which 34 are evaluated ([row counts](../UC-01/README.md#why-a-query-returns-more-rows-than-the-table-counts)). Where the plan lists columns under `compare`, it also compares their values, such as the drawing number, title or issue date. Titles are compared without case, spacing and type of dash. A repeated answer counts each time, so a duplicated revision is reported. CQ 2.2, 9.1, 9.3 and 9.5 return a count or the details of a file instead of sheets, so the verifier compares their whole rows over every page of the file. The counts must equal [cq-comparison.csv](../UC-01/expected-results/cq-comparison.csv): after review, every expected answer matches and none is missing or unexpected.

For the joined graphs the verifier compares the after-review answers on the pages in scope with the [expected answers](../integrated/expected-results/) as whole rows. An answer about a project has no page and is always compared.

[Verify](../.github/workflows/verify.yml) also rebuilds the joined graphs and fails if they differ from the committed files. It runs the same command on pull requests, pushes to the main branch and manual dispatch. It checks out the pinned ADIRO revision, verifies the Jena archive against its SHA-512 digest and uses read-only repository permissions. On the main branch only, if the results differ from the committed archive after all checks pass, a separate job commits the new [archive](../results/) and its checksum. The [page comparison](../scripts/compare_pages.py) between UC-01 and UC-03 is separate and runs locally.
