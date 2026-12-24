# ADIRO Validation

This repository provides the validation datasets and supporting materials for the paper *ADIRO: An Ontology Suite for Auditable Information Extraction from Engineering Drawings*.

The validation uses real-world engineering drawings to assess whether ADIRO can represent extracted information and its provenance, and support the competency questions (CQs) defined for the selected use cases. The repository includes RDF instance graphs (ABoxes), executable SPARQL queries, review records and expected results to enable reproducibility and reuse.

The ontology modules, their specifications, competency questions and SHACL shapes are maintained in the [ADIRO repository](https://github.com/BuroHappoldMachineLearning/ADIRO).

## Use cases

| Use case | Data availability | Where to start |
| --- | --- | --- |
| [UC-01 · Title-block search](UC-01/) | Four drawing sets, each with snapshots before and after review | [Queries and results](UC-01/README.md) |
| [UC-03 · Reference navigation](UC-03/) | Four drawing sets, each with snapshots before and after review | [Queries and results](UC-03/README.md) |
| [UC-01 and UC-03 joined](integrated/) | The same four sets, with the UC-01 drawing numbers, titles and scales on the UC-03 graphs | [Queries and results](integrated/README.md) |

## Explore the UC-03 examples

**Which layouts do the symbols on sheet M-1.1 point to?** Run the [first SPARQL query](UC-03/queries/listing-1.rq) on the HOLABIRD drawing set. The [expected answers](UC-03/expected-results/listing-1.csv) show 12 symbols pointing to layouts across seven sheets.

**Which references remain unresolved after review?** Run the [second SPARQL query](UC-03/queries/listing-2.rq) separately on each snapshot and compare the [answers across all four drawing sets](UC-03/expected-results/listing-2.csv). Before review, nine rows represent seven distinct unresolved references. After review, three references remain unresolved, each in a single row.

## Explore UC-01

**Which drawing sheets have no issue date, and why?** Run [CQ 3.5](UC-01/queries/cq-3-5.rq) and [CQ 3.6](UC-01/queries/cq-3-6.rq) separately on each snapshot. After review, the answers on the pages in scope are the 34 DARR sheets whose issue table is printed empty. A reviewer confirmed each of these blanks, so CQ 3.6 reports them as `Empty` and `Accepted` ([expected answers](UC-01/expected-results/cq-3-6-after.csv)). Before review, the same sheets are Pending and five UCCS sheets also lack an accepted date.

[Nine more questions](UC-01/README.md#nine-more-questions) cover drawing numbers, projects, packages, issue dates and source files. [Fifteen others](UC-01/README.md#fifteen-questions-on-the-reviewed-fields) cover titles, scales, project names, people, revisions and stages.

## Reproduce the results

Follow the [setup instructions](docs/reproduction.md) to select the matching ADIRO revision and Apache Jena distribution. Then run the following command from the repository root.

```sh
uv run --python 3.11 scripts/verify.py
```

The command verifies the input files of both use cases and of the graphs that join them. For UC-03 it runs 25 SPARQL queries on each of eight snapshots and compares all 200 results with the [expected row counts and checksums](UC-03/expected-results/queries.csv). It also checks the CQ counts and both worked examples against the generated answers. For UC-01 it runs 27 queries on each of eight snapshots, compares the 216 results with [their checksums](UC-01/expected-results/queries.csv) and matches the answers with the [expected answers](UC-01/README.md#start-with-the-questions). For the [joined graphs](integrated/README.md) it runs three questions on scales and five on the discipline and content type of layouts, and matches their answers in the same way. For every snapshot it runs SHACL validation and compares the report with the recorded warnings. These checks require no source PDFs. See the [automated runs](https://github.com/BuroHappoldMachineLearning/ADIRO-Validation/actions/workflows/verify.yml) for the latest result.

## Documentation

- The [drawing source guide](docs/data-sources.md) lists the four bid sets and explains how to verify a downloaded copy.
- [Validation methodology](docs/validation-methodology.md) explains review decisions, query scope and limits on interpretation.
- [Reproduction guide](docs/reproduction.md) covers prerequisites, generated files and result comparison.
- [Sources and corrections](docs/rights.md) describes the source drawings, what the data contain and how to suggest a correction.
- [Change history](CHANGELOG.md) lists what each version contains, and the [citation metadata](CITATION.cff) shows how to cite the dataset.

## Licence

The data, queries and documentation are licensed under [CC BY 4.0](LICENSE), and the code under [GPL-3.0](LICENSES/GPL-3.0.txt). The source drawings belong to their respective owners. [Licensing](LICENSING.md) lists what each licence covers.
