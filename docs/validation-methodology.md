# Validation methodology

The validation asks what information can be retrieved from an ADIRO instance graph and what evidence explains each answer. The current results cover [UC-01](../UC-01/) and [UC-03](../UC-03/).

## Units of comparison

Each set has its own drawing identifiers. A single graph represents one drawing set in one review state. Loading different sets or states together can introduce spurious matches. Run a query separately on each graph and then aggregate the answers.

**Before** uses the frozen index available for linking, including upstream preparation. **After** includes the reviewed index, accepted field changes, additions and revised links. Both graphs include project, package, source and search context. Both expose accepted relationships as direct RDF triples alongside the evidence behind them. Neither snapshot is a raw model export.

A field correction creates an accepted assertion that supersedes its predecessor for the same subject and field. A newly supplied value has no predecessor. A withdrawal preserves the historical claim. An explicit `NotPrinted` outcome records an absence confirmed during review. An unassigned field alone carries no such conclusion.

## What the checks establish

1. SPARQL queries retrieve answers from the graphs. The reference outputs capture the reviewed snapshot and allow changes in answers to be detected.
2. SHACL evaluates graph constraints using the [pinned ADIRO shapes](https://github.com/BuroHappoldMachineLearning/ADIRO/tree/508af4da87fce5448a9fe16eef8b9ae47065f5ef/data-validation). CQ 7.4 counts only duplicate layout identifier warnings.
3. The [review records](../UC-03/review/) document field decisions and selected source assignments. They also distinguish human decisions from supporting geometry and text extraction.

These checks establish reproducibility of the recorded answers. They do not estimate recall across every mark on the source PDFs or independently verify the accuracy of all automatically accepted values.

## UC-01 review scope

An extraction pipeline read each title block and accepted or left Pending each value. The [issue-date review](../UC-01/review/issue-date-review.csv) covers the 39 issue dates left Pending. On DARR the reviewer confirmed 34 blanks: the issue table is printed but empty. On UCCS the reviewer corrected five dates to the date of the bid set. Each decision is an accepted assertion that supersedes the pipeline's assertion and records the reviewer's note. The reviewers are identified only as persons.

Drawing numbers were not reviewed as part of this run: the published values are those the pipeline accepted. They were later compared with the UC-03 sheet index and equal it on all 326 sheets in scope that the index numbers. The other five, DARR pages 4-8, were read on the rendered page. A second reviewer checked the values of the other published fields that differed from the drawings or were not accepted ([field decisions](../UC-01/review/title-block-field-review.csv), [revision decisions](../UC-01/review/revision-review.csv)). A third reviewer added four revision codes on LCAD that the pipeline had not read. For the [fifteen questions](../UC-01/README.md#fifteen-questions-on-the-reviewed-fields) on these fields, the review and the expected answers rest on the same PDFs, so the after-review results test the queries and not the extraction. The [expected answers](../UC-01/README.md#nine-more-questions) of the nine questions that do not concern missing dates were prepared from the PDFs, the catalogue and the UC-03 sheet index, not from the UC-01 graphs. On UCCS page 15 the original run read a damaged copy of the file. That page was read again from the catalogued file with the same settings ([details](../UC-01/README.md#uccs-page-15)).

## UC-03 review scope

The [field review](../UC-03/review/review.csv) covers 74 views, with 96 previously empty fields and one corrected title. The 89 accepted `NotPrinted` outcomes concern individual caption fields. Group scales were not copied to subviews. The graphical scales on M-4.2 remain graphical.

Standalone tables without drawing content fall outside this scope. The DARR E002 luminaire schedule (R17) was excluded. LCAD S2.2 HEADER SCHEDULE (R49) includes a header detail and was retained. Its unassigned number and scale remain open. The review did not classify every layout by content type. A later review classified the [LCAD layouts](../integrated/README.md#discipline-and-content-type-of-the-lcad-layouts), in the joined graphs only.

### Review of pending assertions

The Before snapshot for Drawing Reference Navigation (UC-DRN) contains 17 assertions explicitly marked as `Pending`, all in DS02 (HOLABIRD). A reviewer checked the pending cases against the original drawings. Several candidate assertions can describe the same ambiguity.

| Assertion kind | Pending assertions | Resolution |
| --- | ---: | --- |
| `DetectedType` | 9 | The reviewer confirmed seven reference symbols and two drawing-number mentions. |
| `ReferencedDrawingField` | 4 | The reviewer selected the correct target drawing for each of two ambiguous references. |
| `ReferencedLayoutField` | 4 | The reviewer checked the source symbols and candidate layouts against drawing M-4.2. After the reviewer corrected the layout number, the unique-match rule resolved both ambiguous references. |

On target drawing M-4.2, the pipeline had read layout number 3 as 1. This left two layouts numbered 1 and no layout numbered 3. Drawings M-1.2 and M-2.2 each contain one symbol referring to layout 1 and one referring to layout 3. On each drawing, the first reference had two candidate targets (`Pending`) and the second had none (`NotFound`). The two `NotFound` cases fall outside the 17 pending assertions. Correcting the target layout number and reapplying the unique-match rule resolved all four references. Their [source layouts](../UC-03/review/source-membership.csv) stayed the same. See [Listing 1.4](../UC-03/queries/listing-2.rq) and the [results before and after review](../UC-03/expected-results/listing-2.csv).

The After snapshot retains all 17 original assertions. Each has an accepted successor linked through `adprov:supersedes`. The provenance graph distinguishes the reviewer’s decisions (`A01`) from the links accepted by the software agent (`A03`) under rule `P06`.

### Stratified spot checks

For Drawing Reference Navigation (UC-DRN), a reviewer checked all 171 [sampled cases](../UC-03/review/stratified-sample.csv) against the original drawings and reported no issues in the sample. The manifest records the selection and review focus for each case. The finding is recorded for the sample as a whole.

The review covered automatically accepted references and included checks on standalone drawing numbers and cases excluded from detection. The unit of sampling was an occurrence, which can give rise to several assertions or none. The checks do not estimate overall accuracy or recall.

Candidates from the four drawing sets were sorted by occurrence ID and processed in the order below. The first three strata include all 41 eligible occurrences. The remaining 130 were drawn at random without replacement using seed `20261213`. Each step excluded occurrences already selected, including when sampling drawing-number matches in the final step.

| Stratum | Cases | Selection criteria |
| --- | ---: | --- |
| `INL_TIGHT` | 17 | Inline references identified from three tightly grouped tokens in the PDF text. |
| `INL_AMP` | 1 | Inline reference with a bare ampersand in the same text run. |
| `LEG` | 23 | Template-matched symbols with legend-related text within the symbol box expanded by 200 PDF points on each side. |
| `SYM` | 30 | Other symbols identified by deterministic template matching. |
| `INL_RUN` | 30 | Inline references identified by parsing PDF text runs. |
| `NEG_MECH` | 10 | Drawing numbers classified as standalone by a mechanical rule. |
| `NEG_REV` | 10 | Drawing numbers classified as standalone after review of a graphical divider. |
| `OOS` | 20 | Out-of-scope occurrences with a recorded bounding box and no detection. |
| `DN` | 30 | Remaining references with a drawing-number match to a target sheet. |

In the manifest, `set` identifies the drawing set and `pdf_page` counts from 1. The original extraction identifier (`occurrence_id`) uses a zero-based page index and is distinct from an RDF IRI.

### Review of reference targets on M-1.1

For [Listing 1.3](../UC-03/queries/listing-1.rq) in Drawing Reference Navigation (UC-DRN), a reviewer checked all 12 reference symbols on DS02 drawing M-1.1 against the original drawings and confirmed the intended target layout for each symbol. The [results before and after review](../UC-03/expected-results/listing-1.csv) show the same 12 links to 12 distinct layouts across seven drawings.

### Review of unresolved references

After review, three reference symbols remained without an accepted target layout. Two symbols on drawings FP0.1 and P0.1 in DS04 (UCCS) are legend examples with no intended target. The third, on drawing A1.2 in DS03 (LCAD), contains a misprinted reference to a layout on drawing A1.1. The reviewer confirmed all three `NotFound` outcomes. The provenance graph retains the original assertions and records the reviewer’s confirmation through accepted assertions linked by `adprov:supersedes`.

### Source layouts and target links

The [membership table](../UC-03/review/source-membership.csv) records the source of each reference symbol. The source layout holds the symbol. Its target is the view to which that symbol points. Correcting one relationship need not change the other.

- The original rule selected a layout when exactly one annotated view rectangle on the page contained the full recorded box within 0.01 PDF points per boundary. Of 722 unique matches, 715 used symbol boxes and seven used drawing-number boxes. The final symbol boxes yield the same unique views.
- Two LCAD symbols lay inside overlapping rectangles. The reviewer chose TRASH ENCLOSURE on S2.1 and SAFE ROOM ROOF FRAMING on S2.2. Each source relationship is recorded as an RDF statement attributed to the reviewer.
- On UCCS A9.3.1, PDF page 38, the reviewer [added four layouts](../UC-03/review/manual-layouts.csv). The printed frame type codes A, AF, D1 and DF serve as local layout identifiers. FRAME ELEVATIONS is the group heading. Individual titles and scales remain unset. Reviewer A07 and step S22 record the manual additions and four accepted identifier assertions. Step S23 records the native text evidence, approximate view boundaries and containment test. Coordinates use PDF points on the displayed page, with origin at top left and bounds ordered x-min, y-min, x-max, y-max.
- Six existing symbols fall uniquely inside DF. Their source edges record the geometry step. All six point to A9.3.2 and contribute one distinct pair to CQ 3.2. The other three views received no additional symbol transcription.

In total, 730 of 737 symbols have a source layout. Seven legend examples remain attached to a sheet. A source edge uses `hasReferenceSymbol` directly. Symbol type acceptance and target linking each have their own evidence.

### Detection and provenance

Reference symbol detection follows a candidate-based search strategy, where detected drawing numbers serve as spatial anchors. Pages on which the detector was successfully applied to eligible candidates are considered searched.

For CQ 5.5, the records establish a symbol search on 182 pages, 71 of which lack a stored symbol. A separate drawing-number replay covers 344 pages, 167 of which lack a stored mention. The 238 results count page and search-kind pairs. A page may appear twice. Missing detections alone cannot prove physical absence.

The model, agents, steps, runs and rules use opaque identifiers. Runtime and configuration are omitted. Confidence scores belong to model assertions. Seven human-accepted symbol types have no assigned model score. CQ 6.2 includes historical links. CQ 7.3 counts both drawing and layout assertions, so its row count can exceed the number of references.
