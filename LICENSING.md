# Licensing

The validation data and documentation are licensed under CC BY 4.0. The code is licensed under GPL-3.0. The [ADIRO ontology suite](https://github.com/BuroHappoldMachineLearning/ADIRO/blob/main/LICENSING.md) uses the same two licences.

| What | Where | Licence |
| --- | --- | --- |
| RDF graphs, review records and the UC-01 plan | `UC-01/`, `UC-03/`, `integrated/` | [CC BY 4.0](LICENSE) |
| SPARQL queries and expected results | `UC-01/`, `UC-03/`, `integrated/` | [CC BY 4.0](LICENSE) |
| Query results archive | `results/` | [CC BY 4.0](LICENSE) |
| Drawing-set catalogue | `sources/` | [CC BY 4.0](LICENSE) |
| Documentation, change history, citation metadata and checksums | `docs/`, the README files, `CHANGELOG.md`, `CITATION.cff`, `LICENSING.md`, `SHA256SUMS` | [CC BY 4.0](LICENSE) |
| Code, tests, workflows and Git settings | `scripts/`, `.github/`, `.gitignore`, `.gitattributes` | [GPL-3.0](LICENSES/GPL-3.0.txt) |

## What these licences do not cover

The licences cover our own work: the annotations and their structure in the instance graphs (ABox), the review records, queries, documentation and code.

- **Source drawings.** The drawings, and the short pieces of text quoted from them, such as drawing numbers, titles and dates, belong to their respective owners. This repository identifies the drawings by link and SHA-256 digest and does not include them.
- **ADIRO.** The ontology modules, SHACL shapes and validator are maintained in the [ADIRO repository](https://github.com/BuroHappoldMachineLearning/ADIRO) under its own terms.

[Sources and corrections](docs/rights.md) describes each drawing set and how to suggest a correction.

## Attribution

When you reuse the data or documentation, name *ADIRO Validation*, link to this repository and to the [CC BY 4.0 licence](https://creativecommons.org/licenses/by/4.0/), and say whether you made changes. [CITATION.cff](CITATION.cff) gives the citation.
