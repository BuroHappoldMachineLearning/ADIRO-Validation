# UC-01 · Title-block search

Which drawing sheets have no issue date, and why? Which belong to a project, and in which file is a sheet stored? Who drew it, and at which stage was it issued? This use case answers 26 competency questions of the [UC-01 specification](https://github.com/BuroHappoldMachineLearning/ADIRO/tree/508af4da87fce5448a9fe16eef8b9ae47065f5ef/docs/specification/use-cases/UC-01). It covers the same four [drawing sets](../docs/data-sources.md) as UC-03, in two review states.

An extraction pipeline read the title block of each sheet and recorded each value as an ADIRO assertion. It accepted some values and left the rest Pending. Reviewers then checked the 39 Pending issue dates and the [other published fields](#review-records). Each decision is a new accepted assertion. It supersedes the pipeline's assertion, if there is one.

## Start with the questions

The two questions below show what the review changed. [Nine more](#nine-more-questions) and [fifteen on the reviewed fields](#fifteen-questions-on-the-reviewed-fields) use the same graphs.

| Question | Query | Expected answer |
| --- | --- | --- |
| CQ 3.5: Which drawing sheets have no issue date? | [cq-3-5.rq](queries/cq-3-5.rq) | [Before review](expected-results/cq-3-5-before.csv), [after review](expected-results/cq-3-5-after.csv) |
| CQ 3.6: Why does each of them have none? | [cq-3-6.rq](queries/cq-3-6.rq) | [Before review](expected-results/cq-3-6-before.csv), [after review](expected-results/cq-3-6-after.csv) |

After review, both queries return exactly the 34 DARR sheets of the expected answers on the pages in scope. Those sheets print an empty issue table, and the reviewer confirmed each blank, so CQ 3.6 gives `Empty` and `Accepted`. CQ 3.5 is validated. CQ 3.6 is partially validated, because `Empty` is the only reason that occurs after review. Before review the same 34 sheets are Pending, and five UCCS sheets have no accepted date.

| State | CQ 3.5 (matched / missing / unexpected) | CQ 3.6 |
| --- | ---: | ---: |
| Before review | 34 / 0 / 5 | 33 / 1 / 6 |
| After review | 34 / 0 / 0 | 34 / 0 / 0 |

[cq-comparison.csv](expected-results/cq-comparison.csv) records these counts, and those of the [other questions](#nine-more-questions). For CQ 3.5 and CQ 3.6, two cover sheets fall outside the pages in scope in every row.

### Why a query returns more rows than the table counts

CQ 3.5 and CQ 3.6 read every sheet in a graph, including the covers. The DARR and UCCS covers (PDF page 1 of each) have no issue date, so both queries return them. They are not part of the evaluation. The [plan](plan.json) leaves them out of `pages_in_scope`, and the [verifier](../scripts/verify.py) removes them before it compares the answers. The queries themselves are unchanged. Both CQs return the same number of rows:

| Set | Rows returned, before → after | Cover sheet removed | Answers compared, before → after |
| --- | ---: | --- | ---: |
| DARR | 35 → 35 | page 1 | 34 → 34 |
| UCCS | 6 → 1 | page 1 | 5 → 0 |
| HOLABIRD, LCAD | 0 → 0 | none | 0 → 0 |

To get the evaluated answers when you run a query yourself, drop the row for page 1.

## Nine more questions

These questions use the drawing numbers, issue dates and catalogue data. The specification's examples, such as drawing "ST-101", do not occur in the four sets, so each query uses a value that does. The expected answers were prepared from the sources below before the queries were run.

| Question | Query | Expected answer | Source of the expected answer | Status |
| --- | --- | --- | --- | --- |
| CQ 1.1: Which drawings have a number beginning with "S"? | [cq-1-1.rq](queries/cq-1-1.rq) | [15 sheets](expected-results/cq-1-1.csv) | The UC-03 sheet index for 10 sheets, each number also found in the text of its PDF page. The title blocks of DARR pages 4-8, read on the rendered page, for the other 5. | Validated |
| CQ 2.1: Which drawings belong to project "LCAD Base Station #2"? | [cq-2-1.rq](queries/cq-2-1.rq) | [48 sheets](expected-results/cq-2-1.csv) | Catalogue and pages in scope | Validated |
| CQ 2.2: How many drawings are registered under project "UCCS Cybersecurity & Space ISAC Expansion"? | [cq-2-2.rq](queries/cq-2-2.rq) | [133](expected-results/cq-2-2.csv) | Page count of the PDF | Validated |
| CQ 3.2: Which drawings were issued after 1 January 2021? | [cq-3-2.rq](queries/cq-3-2.rq) | [159 sheets](expected-results/cq-3-2.csv) | The dates printed on the PDF pages | Partially validated |
| CQ 8.1: Which drawings belong to the Darrington Library bid set package? | [cq-8-1.rq](queries/cq-8-1.rq) | [39 sheets](expected-results/cq-8-1.csv) | Catalogue and pages in scope | Validated |
| CQ 9.1: In which file, and on which page, is drawing "S101" stored? | [cq-9-1.rq](queries/cq-9-1.rq) | [DARR PDF, page 4](expected-results/cq-9-1.csv) | The PDF and the catalogue | Validated |
| CQ 9.2: Which drawings are in file "MEP-Holabird-Bid-Set-Drawings.pdf"? | [cq-9-2.rq](queries/cq-9-2.rq) | [138 sheets](expected-results/cq-9-2.csv) | Pages in scope | Validated |
| CQ 9.3: Which files hold more than one drawing? | [cq-9-3.rq](queries/cq-9-3.rq) | [All four](expected-results/cq-9-3.csv) | Page counts of the PDFs | Partially validated |
| CQ 9.5: Where was the file of drawing "S101" obtained from? | [cq-9-5.rq](queries/cq-9-5.rq) | [Sno-Isle Libraries](expected-results/cq-9-5.csv) | Catalogue | Partially validated |

After review, every answer matches and none is missing or unexpected. Before review, only CQ 3.2 differs: it returns 154 of the 159 sheets. The other five are the UCCS sheets whose dates were still Pending.

Three queries also return pages out of scope, which the verifier removes using `pages_in_scope` in the [plan](plan.json). After review, CQ 3.2 returns 185 rows (159 in scope), CQ 8.1 returns 40 (39 in scope) and CQ 9.2 returns 149 (138 in scope).

What these results do not show:

- **CQ 2.1, 2.2, 8.1, 9.2 and 9.3** use only the projects, packages, files and pages recorded from the catalogue and the PDFs. They test how the graph links them to the sheets, not what the pipeline read from the title block. **CQ 9.1 and 9.5** test the extraction only through the drawing number that selects the sheet.
- **CQ 2.2 and 9.3** return totals, from which single pages cannot be removed. They count every page of a file, including covers and pages out of scope.
- **CQ 3.2** also asks which drawings may have been issued after the date, because only a month is printed. No sheet here has such a date as its own issue date, so that part is not tested. (UCCS page 2 prints one, "XXMAY2021", but for a revision, Addendum 01.)
- **CQ 9.3** asks for files with more than one drawing. All four files hold many, so no file tests that a file with a single drawing is left out.
- **CQ 9.5** also follows a file back to the file it was made from. No file here was made from another, so that part is not tested.

## Fifteen questions on the reviewed fields

These questions use the titles, scales, project names, people and revisions of the title blocks. The expected answers come from the text of the PDF pages, or from the rendered page where the text is missing (DARR pages 4-8 and most LCAD issue tables). Unlike those of the nine questions above, some were prepared after the extracted values had been seen.

| Question | Query | Expected answer | Before → after review, matched | Status |
| --- | --- | --- | ---: | --- |
| CQ 1.2: What is the title of each drawing? | [cq-1-2.rq](queries/cq-1-2.rq) | [331 titles](expected-results/cq-1-2.csv) | 316 → 331 | Validated |
| CQ 1.3: Which drawings are drawn at a given scale? | [cq-1-3.rq](queries/cq-1-3.rq) | [4 sheets](expected-results/cq-1-3.csv) | 0 → 4 | Validated |
| CQ 1.5: Which drawings state no scale? | [cq-1-5.rq](queries/cq-1-5.rq) | [327 sheets](expected-results/cq-1-5.csv) | 325 → 327 | Validated |
| CQ 2.3: Which project does the title block name? | [cq-2-3.rq](queries/cq-2-3.rq) | [331 sheets](expected-results/cq-2-3.csv) | 327 → 331 | Validated |
| CQ 2.4: Which drawings are filed under another project than their title block names? | [cq-2-4.rq](queries/cq-2-4.rq) | [None](expected-results/cq-2-4.csv) | 4 unexpected → 0 | Partially validated |
| CQ 3.1: What is the latest revision code of a drawing? | [cq-3-1.rq](queries/cq-3-1.rq) | [7 sheets](expected-results/cq-3-1.csv) | 2 → 7 | Partially validated |
| CQ 3.3: How many revisions does a drawing have, and when was each issued? | [cq-3-3.rq](queries/cq-3-3.rq) | [456 revisions](expected-results/cq-3-3.csv) | 205 → 456 | Partially validated |
| CQ 3.4: Which revision table was revision "1" read from? | [cq-3-4.rq](queries/cq-3-4.rq) | [1 table](expected-results/cq-3-4.csv) | 0 → 1 | Partially validated |
| CQ 4.1: Which drawings did each person author? | [cq-4-1.rq](queries/cq-4-1.rq) | [53 sheets](expected-results/cq-4-1.csv) | 0 → 53 | Validated |
| CQ 4.2: Which drawings did each person check? | [cq-4-2.rq](queries/cq-4-2.rq) | [5 sheets](expected-results/cq-4-2.csv) | 0 → 5 | Validated |
| CQ 4.4: Which drawings have no recorded author? | [cq-4-4.rq](queries/cq-4-4.rq) | [278 sheets](expected-results/cq-4-4.csv) | 278 → 278 | Validated |
| CQ 4.5: Which drawings have no checker or no approver? | [cq-4-5.rq](queries/cq-4-5.rq) | [326 sheets](expected-results/cq-4-5.csv) | 326 → 326 | Validated |
| CQ 4.6: Why does a drawing have no author? | [cq-4-6.rq](queries/cq-4-6.rq) | [278 reasons](expected-results/cq-4-6.csv) | 0 → 278 | Partially validated |
| CQ 7.1: Which drawings have a latest revision issued for construction? | [cq-7-1.rq](queries/cq-7-1.rq) | [None](expected-results/cq-7-1.csv) | 0 → 0 | Partially validated |
| CQ 7.3: Which drawings were issued at RIBA Stage 4 or later? | [cq-7-3.rq](queries/cq-7-3.rq) | [117 sheets](expected-results/cq-7-3.csv) | 71 → 117 | Validated |

After review, every answer on the pages in scope matches and none is missing or unexpected. [cq-comparison.csv](expected-results/cq-comparison.csv) also gives the missing and unexpected answers before review. For example, CQ 4.4 matched all 278 sheets before review, but it also returned the 53 whose author was still Pending.

Because no drawing is issued for construction, [cq-7-1-tender.rq](queries/cq-7-1-tender.rq) is a control: the same query for tender. It finds [all 106 UCCS sheets](expected-results/cq-7-1-tender.csv) after review, and 36 before.

What these results do not show:

- **Circular evidence.** For all fifteen questions, the review and the expected answers rest on the same evidence: the PDF text and pages. The after-review counts show that the queries work. The before-review counts show how much was read.
- **CQ 1.2** ignores case, spacing and the type of dash when it compares titles.
- **CQ 2.3 and 2.4** link a title block to a catalogue project when the value holds the project's identifying words, such as "Base Station #2". No drawing here is filed under a wrong project, so CQ 2.4 has no real case.
- **CQ 3.1** has seven real cases, because only seven sheets in scope print a revision code: `0` on six LCAD sheets, each with one revision, and `1` on UCCS page 2. The latest revision is the one with the latest issue date, as in CQ 7.1. On UCCS page 2 the answer is marked as uncertain: Addendum 01 is dated only May 2021, and the bid set 4 May 2021. No sheet here has a code on an earlier revision, so none tests that such a code is left out. A revision with no issue date is not returned.
- **CQ 3.3** has dated revisions on UCCS and LCAD only. It does not compare revision codes.
- **CQ 3.4** has one real case: only one revision has the code "1". Before review the pipeline had read this code for the sheet, but not for a row of the table.
- **CQ 4.2** has one checker. **CQ 4.6** has one reason, `NotPrinted`, so it is partially validated.
- **CQ 7.1** and its control have dated purposes of issue on UCCS only.
- **CQ 7.3.** Every sheet that prints a stage prints "Construction Documents", so no sheet tests that one with earlier stages only is left out.

### How revisions, stages and purposes are recorded

- **UCCS:** each printed row of an issue table is one `DrawingRevision`: 397 rows on the 106 sheets in scope. The name printed in the row is the revision's `rdfs:label`. The count is the number of printed issues, not of changes to the drawing. Only the latest issue is available as a drawing; the earlier ones are known from the table only.
- **LCAD:** the same rule gives one revision on each of the 48 sheets, "Bid & Permit Set" of 15 April 2022. The pipeline read all 48 names and dates. Pages 33-38 also print the code `0`. The pipeline read it on pages 34 and 38, and a reviewer added it on pages 33, 35, 36 and 37 in the after-review state.
- **"Construction Documents", "Design Development" and "Schematic Design"** are stages: they are phases of the AIA in ADIRO, each matched to a RIBA stage.
- **"Bid Set"** is a purpose of issue (tender), as in ADIRO's list of purposes, and not a stage. A sheet that prints only "Bid Set" is therefore not an answer to CQ 7.3. If it were a stage, CQ 7.3 would expect 326 sheets.
- **DARR pages 30-40** print "Construction Documents" with no date and a blank revision table. ADIRO records a stage of a revision only, so each of these sheets has one revision with no code, name or date.
- **Addendum 01** (UCCS page 2) is dated "XXMAY2021", recorded as May 2021 with no day. CQ 7.1 for tender therefore marks that sheet as uncertain.
- **HOLABIRD** prints "Bid Set" and a date below the sheet number, not in a table. Its revision table is blank, so it has no revision. The DARR sheets other than pages 30-40 have no filled revision row either; pages 4-8 print "Permit" and a date, but not in a table.
- **Purposes not recorded:** "Bid Set" on DARR and HOLABIRD, "Permit Set" and "Permit" on DARR, and "Bid & Permit Set" on LCAD, which ADIRO's list of purposes does not contain.

## Choose a snapshot

Each [data](data/) subdirectory contains `before.promoted.ttl` and `after.promoted.ttl`. Load one file at a time. Promotion is already applied: each accepted value that no accepted assertion supersedes is also a property of its sheet, such as `admeta:issueDate`. The queries need no ontology module and no reasoning.

The [plan](plan.json) identifies each set by its PDF digest and gives the pages that the expected answers cover.

| Set | Sheets | Pages in scope | Sheets with an issue date, before → after | Accepted issue-date assertions, before → after | Pending, before → after |
| --- | ---: | --- | ---: | ---: | ---: |
| [DARR](data/DARR/) | 40 | 2-40 | 5 → 5 | 5 → 39 | 34 → 0 |
| [HOLABIRD](data/HOLABIRD/) | 149 | 1-128, 131-135, 145-149 | 138 → 138 | 138 → 138 | 0 → 0 |
| [LCAD](data/LCAD/) | 48 | 1-48 | 48 → 48 | 48 → 48 | 0 → 0 |
| [UCCS](data/UCCS/) | 133 | 2-92, 94-108 | 101 → 106 | 101 → 106 | 5 → 0 |

The counts cover the pages in scope ([review-counts.csv](expected-results/review-counts.csv)). An accepted assertion either gives a date or records an accepted blank: on DARR, 34 of the 39 accepted assertions after review are confirmed blanks, so those sheets still have no issue date. No assertion is Rejected. The issue-date review left nothing to decide on HOLABIRD and LCAD.

## What the graphs contain

- Every sheet, its one-based PDF page and its file. Each file has the name, digest, source URLs, project and package from the [catalogue](../sources/drawing-sets.csv), the same values UC-03 records.
- The assertions on drawing number, issue date, title, scale, project name, and drawn, checked and approved by: each value or outcome (such as `Empty`), its acceptance, and what it supersedes. Each review decision includes the reviewer's note.
- The project each title block names, and the [revisions](#how-revisions-stages-and-purposes-are-recorded) with their code, date, stage and purpose. A script derived these from the title-block text the pipeline read, so what it accepted has `adprov:acceptedBy <urn:bhml:agent:title-block-rules>`.
- The people named by the title blocks, as printed initials. The same initials in one PDF are one person.
- The reviewers are the anonymous `urn:bhml:person:reviewer-1` (issue dates), `urn:bhml:person:reviewer-3` (four LCAD revision codes) and `urn:bhml:person:reviewer-2` (all other decisions). Values the pipeline accepted have `adprov:acceptedBy <urn:bhml:agent:extraction-pipeline>`.

**Withheld values.** LCAD prints no "checked by" field, and the review found that the 11 values the pipeline recorded for it come from other fields. Both states give `[withheld]` instead of all 11, with a comment. Site addresses printed with a project name are left out, also with a comment.

The other title-block text and the title-block images are left out. Model provenance is also left out: runs, steps, settings, models, prompts and acceptance policies.

## Review records

- [issue-date-review.csv](review/issue-date-review.csv) holds the 39 decisions. On DARR, 34 blanks were confirmed. On one of these sheets the pipeline had read the architect's certification date, which is not an issue date. On UCCS, five sheets received the bid-set date 2021-05-04. On one of them it replaces the date of the construction documents. Each row names the pipeline assertion it reviewed.
- [title-block-field-review.csv](review/title-block-field-review.csv) holds 384 decisions on the other fields: 15 titles, 6 scales, 11 project names, 331 authors, 16 checkers and 5 approvers. Of the authors, 278 are sheets that print no author field; 23 of these carry an architect's certificate, which does not say who drew the sheet. `add` marks a value the pipeline had not recorded.
- [revision-review.csv](review/revision-review.csv) holds 255 decisions: 246 UCCS issue rows that were not read or were read without their date, the stage of 5 DARR sheets, and the revision code of 4 LCAD sheets.
- [source-file-names.csv](review/source-file-names.csv) gives the local names and digests under which the extraction run knew two of the PDFs. The DARR copy is byte-identical to the catalogue's file. The UCCS copy is not: it is the damaged copy described under [UCCS page 15](#uccs-page-15).
- [uc03-identifier-mapping.csv](review/uc03-identifier-mapping.csv) pairs each file, project, package, page and sheet IRI here with the UC-03 IRI for the same thing.

### UCCS page 15

The extraction run read a local copy of the UCCS PDF that had one damaged 16 KiB block. Only page 15 was affected: its content stream could not be read, so no field was extracted. The other 132 pages had the same content streams and text as the catalogue's file. The graphs therefore record the catalogue's file for all 133 pages. Page 15 was read again from that file with the same detection, reading and interpretation settings: drawing number A2.1.2, issue date 2021-05-04, accepted.

## Inspect or reproduce

- [Run the checks](../docs/reproduction.md). Besides the expected answers, the verifier compares each query result with the [per-query reference digests](expected-results/queries.csv) and each SHACL report with the [recorded warnings](expected-results/warnings.csv).
- **SHACL** (pinned shapes, Jena engine, one file at a time) finds no violation. It finds one warning for each sheet with no recorded author: 370 before review and 317 after.
- [validation-summary.md](expected-results/validation-summary.md) comes from a separate validation runner. It loaded each state as a whole, with the four sets together, and used pySHACL, HermiT and ADIRO checks 4.0.0. It covers CQ 3.5 and CQ 3.6 only. Its counts for them equal those above, and HermiT found both states consistent. It ran before the other fields were added. Its file fingerprints refer to the files that runner loaded, not to the files here.
- The queries of CQ 1.5, 2.4, 3.5, 3.6, 4.4, 4.6, 7.1 and 7.3 come unchanged from ADIRO checks 4.0.0. Those of CQ 3.2, 3.4, 9.1, 9.3 and 9.5 come from the same release, with the values above. The others were written for this dataset from the specification; CQ 3.1 finds the latest revision as CQ 7.1 does. The extraction used adiro_drawing_metadata 10.1.0 and adiro_provenance 3.0.2. This repository pins the later 11.0.0 and 4.0.0, with the same results. CQ 7.3 needs 10.1.0 or later, which added the AIA phases. A project name is not promoted to the sheet, because `projectName` belongs to a project.
