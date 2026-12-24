# UC-03 · Drawing Reference Navigation (UC-DRN)

This use case examines how ADIRO represents cross-drawing references and supports the inspection of their targets and the evidence behind them.

Which layouts do the reference symbols on a drawing point to? Why does a printed number have no accepted target? The first question can be answered through the accepted semantic graph. The second requires the provenance graph to explain how a reference was interpreted, which targets were considered and how the resulting assertions were reviewed.

The validation uses four real-world [drawing sets](../docs/data-sources.md) and follows the [UC-03 specification](https://github.com/BuroHappoldMachineLearning/ADIRO/tree/508af4da87fce5448a9fe16eef8b9ae47065f5ef/docs/specification/use-cases/UC-03).

## Reproduce the examples in the paper

Section 5.3 of the paper presents two representative competency questions (CQs) for UC-DRN. The table below links each listing to its executable SPARQL query and expected results.

| Competency question | SPARQL query | Results |
| --- | --- | --- |
| **CQ 3.1.** Which layouts do the reference symbols on a drawing point to? | [Listing 1.3](queries/listing-1.rq) (extended CQ 3.1) | [Expected results](expected-results/listing-1.csv) |
| **CQ 7.1.** Why does a printed number have no accepted target? | [Listing 1.4](queries/listing-2.rq) | [Expected results](expected-results/listing-2.csv) |

### CQ 3.1 – Retrieving target layouts

Run the query on drawing set DS02 (HOLABIRD). In both snapshots, the 12 reference symbols on M-1.1 point to the same 12 distinct layouts across seven drawings. A [reviewer checked all 12 targets](../docs/validation-methodology.md#review-of-reference-targets-on-m-11) against the original drawings and confirmed each one. For each accepted link, the results include the target drawing number, layout number and, where available, layout title.

### CQ 7.1 – Explaining unresolved references

Run the query separately on each of the four drawing sets, both before and after review. Combine the results within each review state.

| Review state | Distinct references | Result rows | NotFound | Pending |
| --- | ---: | ---: | ---: | ---: |
| Before review | 7 | 9 | 5 | 4 |
| After review | 3 | 3 | 3 | 0 |

Before review, five references had no matching layout. Two others each had two candidate layouts awaiting review, producing four Pending rows.

On drawing M-4.2 in DS02, the pipeline misread layout number 3 as 1. Correcting this target layout number and reapplying the unique-match rule resolved four references, two on M-1.2 and two on M-2.2. The provenance graph retains the original reading and the accepted assertion that supersedes it.

The three remaining references comprise two legend examples in DS04 (UCCS) and one misprinted reference in DS03 (LCAD). All three `NotFound` outcomes were confirmed by the reviewer.

## Choose a snapshot

Each [drawing set](data/) has a `before.promoted.ttl` and an `after.promoted.ttl`. Load one file at a time. Both snapshots expose accepted links alongside the assertions that explain them. See the [review methodology](../docs/validation-methodology.md) for the differences between states and the [identifier mapping](../docs/data-sources.md#match-paper-identifiers-to-rdf-instances) for the paper's `drn:` notation.

### Reference expressions in Section 5.1

| Reference type | RDF class | Before review | After review |
| --- | --- | ---: | ---: |
| Graphical symbol | `ReferenceSymbol` | 730 | 737 |
| Inline reference | `InlineLayoutDrawingReference` | 121 | 123 |
| Standalone drawing reference | `StandaloneDrawingReference` | 743 | 743 |
| **All reference expressions** | | **1,594** | **1,603** |

The paper reports the **after-review** totals. Count each expression once, even when it names several layouts. Multiple symbols can also point to the same layout.

### Drawing sets after review

| Paper | Set | Sheets | Layouts | Distinct target layouts | Reference symbols |
| --- | --- | ---: | ---: | ---: | ---: |
| DS01 | [DARR](data/DARR/) | 40 | 138 | 87 | 112 |
| DS02 | [HOLABIRD](data/HOLABIRD/) | 149 | 325 | 95 | 129 |
| DS03 | [LCAD](data/LCAD/) | 48 | 156 | 51 | 126 |
| DS04 | [UCCS](data/UCCS/) | 133 | 361 | 140 | 370 |
| **Total** | | **370** | **980** | **373** | **737** |

Of 980 layouts, 905 have an identifier, title and scale. All 373 linked targets have all three fields. The [drawing-set table](../docs/data-sources.md#drawing-sets-in-the-paper) explains why the title-block evaluation covers 331 drawings. Five DARR structural sheets were [outside layout detection](../docs/data-sources.md#sheets-without-layouts-in-darr) and have no layouts.

## CQ coverage

The verifier runs 23 batch SPARQL queries and the two paper examples on each snapshot. CQ 7.4 uses SHACL. The [count table](expected-results/counts.csv) gives the result rows per state and the after-review breakdown by set. A zero means the check ran and found no matching rows. A skipped check has no result.

| UC-DRN CQs | Status | What the results cover |
| --- | --- | --- |
| [1.1](queries/1.1.rq), [1.2](queries/1.2.rq) | Executed | Symbols and counts by source drawing number. Six sheets lack a drawing number. |
| 1.3, 1.4, I1, I2 | Skipped | The graphs lack the layout content types required to distinguish details, sections and other view types. I1 and I2 correspond to CQ-I 1 and CQ-I 2 in the specification. |
| [2.1](queries/2.1.rq), [2.2](queries/2.2.rq) | Executed | Symbols and source drawings by target drawing and layout number. |
| [3.1](queries/3.1.rq), [3.2](queries/3.2.rq), [3.3](queries/3.3.rq) | Executed | Outgoing targets, incoming source layouts and connected drawings. Batch CQ 3.1 returns distinct targets per drawing number. Listing 1.3 keeps individual symbols. |
| [4.1](queries/4.1.rq), [4.2](queries/4.2.rq), [4.3](queries/4.3.rq) | Executed | Printed drawing-number occurrences, distinct target layouts and the drawing denoted by each occurrence. |
| [5.1](queries/5.1.rq), [5.2](queries/5.2.rq), [5.3](queries/5.3.rq) | Executed | Source files and pages, detection steps and symbol boxes. Configuration details are omitted. Seven human-accepted symbol types have no model confidence after review. |
| [5.4](queries/5.4.rq), [6.1](queries/6.1.rq) | Restricted | Both require a drawing-number reading and omit references with multiple readings for one component. The two affected cases on HOLABIRD PDF pages 43 and 44 remain in the graphs. Each query returns 1,737 rows across 858 references after review. |
| [5.5](queries/5.5.rq) | Restricted | Only recorded searches qualify. The 238 rows count page and search-kind pairs. An empty search result cannot establish physical absence. |
| [6.2](queries/6.2.rq) | Executed | Assertions from linking steps that used a subsequently revised index, including historical assertions. |
| [6.3](queries/6.3.rq) | Negative case only | Neither state contains a qualifying layout assertion based on a superseded drawing-number assertion. |
| [6.4](queries/6.4.rq) | Restricted | After review, 2,786 rows cover 932 numbered layouts and include 21 explicit outcomes. The 48 unnumbered layouts remain addressable by IRI. |
| [7.1](queries/7.1.rq), [7.2](queries/7.2.rq), [7.3](queries/7.3.rq), [7.5](queries/7.5.rq) | Executed | Unresolved numbers, inconclusive readings, target decisions and pending or rejected detections. CQ 7.3 counts drawing and layout assertions separately. |
| 7.4 | SHACL | Only duplicate layout numbers contribute to this CQ. |

### SHACL results

| Review state | Violations | Missing author warnings | Duplicate layout number warnings (CQ 7.4) |
| --- | ---: | ---: | ---: |
| Before | 0 | 370 | 6 |
| After | 0 | 370 | 5 |

The [warning records](expected-results/warnings.csv) include one authorship warning per sheet in each state. The UC-DRN snapshots omit authorship values, so the warnings alone cannot show whether the drawings name an author. Correcting layout 3 on DS02 drawing M-4.2 clears one duplicate-number warning. The other five reflect the numbers printed on DS04 drawing A0.2.

## Inspect or reproduce

- [Run the checks](../docs/reproduction.md) and compare individual results with the [per-query reference digests](expected-results/queries.csv).
- The [metrics table](expected-results/metrics.csv) separates whole-inventory figures from linked targets by set and state.
- [Field review](review/review.csv), [manual additions](review/manual-layouts.csv) and [source membership](review/source-membership.csv) record different kinds of review evidence.
- The [stratified sample](review/stratified-sample.csv) lists the 171 cases checked against the drawings. See the [selection method and review finding](../docs/validation-methodology.md#stratified-spot-checks).
