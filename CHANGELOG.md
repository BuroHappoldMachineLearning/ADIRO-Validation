# Change history

## Unreleased

- Added graphs that join the UC-01 drawing numbers, titles and scales to the UC-03 layouts and references, with the script that builds them. Documented the results of CQ 1.4, 1.6 and 1.7 on them.
- Corrected five LCAD layout scales in the joined after-review graph, with a record of each decision. The UC-03 snapshots are unchanged.
- Extended verification to the joined graphs: a rebuild check, query checksums, SHACL warnings and the answers of CQ 1.4, 1.6 and 1.7 on the pages in scope.
- Stated that five DARR structural sheets were outside layout detection.
- Added the revision code `0` on LCAD pages 33, 35, 36 and 37 to the UC-01 after-review graph, as four review decisions. No query result changed.
- Moved the pinned ADIRO revision to drawing metadata 11.0.0 and provenance 4.0.0. The paper names drawing metadata 11.0.0. No query result changed.
- Documented the UC-01 data on the 37 sheets outside the evaluation.
- Listed the joined graphs in the README and in the licence table.
- Marked CQ 3.6 and 4.6 as partially validated, because only one reason occurs in each after review, and gave CQ 1.4, 1.6 and 1.7 the same status. Documented that a revision count is the number of printed issues. No query result changed.
- Added UC-01 CQ 3.1, the latest revision code of a drawing, with its query and expected answers. No earlier result changed.
- Added the discipline and content type of the 156 LCAD layouts to the joined graphs, as proposed and as reviewed by a person, with CQ 5.1, 5.2, 6.1, 6.2 and CQ-I 3. No earlier result changed.

## 1.0.0

- Named the dataset authors in the citation metadata, and described the source drawings, with a contact for corrections.
- Licensed the data, queries and documentation under CC BY 4.0 and the code under GPL-3.0, and stated what the licences cover.
- Automatically rebuild the SPARQL results ZIP and its SHA-256 checksum after successful verification. On the main branch, CI commits the update when the results change.
- Mapped the paper’s drawing-set codes and instance identifiers to the UC-DRN graphs and documented how to reproduce Listings 1.3 and 1.4.
- Documented reference counts by review state, CQ coverage and SHACL warnings. Updated comments in all 25 UC-DRN queries and refreshed their file checksums. Query logic and expected results are unchanged.
- Added the UC-DRN sample manifest and documented how the reviewer checked 171 cases across nine strata.
- Added UC-03 graphs for DARR, HOLABIRD, LCAD and UCCS, with a separate snapshot for each review state.
- Recorded source information, field review decisions, manual layout additions and symbol membership.
- Included 23 batch queries, two worked examples and checks for query results and SHACL warnings.
- Added UC-01 graphs for the same four drawing sets, before and after review of the Pending issue dates, with CQ 3.5 and CQ 3.6, their expected answers and the 39 review decisions.
- Added nine more UC-01 questions on the same graphs: CQ 1.1, 2.1, 2.2, 3.2, 8.1, 9.1, 9.2, 9.3 and 9.5, with their expected answers.
- Added 14 UC-01 questions on titles, scales, project names, people, revisions and stages: CQ 1.2, 1.3, 1.5, 2.3, 2.4, 3.3, 3.4, 4.1, 4.2, 4.4, 4.5, 4.6, 7.1 and 7.3, with their expected answers and 635 review decisions. People appear only as printed initials.
- Moved the pinned ADIRO revision to drawing metadata 10.1.0 and provenance 3.0.2, which CQ 7.3 needs. No earlier result changed.
- Recorded the catalogue's source information in the UC-01 graphs and mapped their identifiers to UC-03.
- Extended verification to UC-01: query checksums, SHACL warnings and the CQ answers on the pages in scope.
- Automated UC-03 verification on GitHub Actions and added checks for the CQ count table and both worked examples.
- Added a read-only page comparison for incoming UC-01 exports.
