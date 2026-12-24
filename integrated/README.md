# UC-01 and UC-03 joined

These graphs hold the drawing numbers, titles and scales of [UC-01](../UC-01/README.md) and the layouts and references of [UC-03](../UC-03/README.md) in one place, with the discipline and content type of the LCAD layouts. Use them for questions that need both use cases, such as the scale that applies to a layout, or that need the kind of a layout. To reproduce the results in the paper, use the snapshots in `UC-01/data` and `UC-03/data`, which the join only reads.

Each [drawing set](data/) has a `before.promoted.ttl` and an `after.promoted.ttl`, built from the snapshots of the same name. Rebuild all eight with:

```sh
uv run scripts/join_use_cases.py
```

## What the join changes

UC-03 is the base, and its identifiers are kept. The [identifier mapping](../UC-01/review/uc03-identifier-mapping.csv) pairs its sheets with those of UC-01.

- **Drawing numbers, titles and scales come from UC-01 only.** The UC-03 number of each sheet and the assertion behind it are replaced by those of UC-01, so each value has one record. UC-03 had no drawing titles or drawing scales. The UC-01 assertions, including the review decisions and what they supersede, keep their identifiers, and their subject is now the UC-03 sheet.
- **Layout titles and scales stay those of UC-03,** apart from the five scales below. They are printed below each view and are not the title and scale of the drawing.
- **Five LCAD layout scales are corrected by a person,** in the after-review graph only. The [scale review](review/layout-scale-review.csv) lists each value read, the decision and the reason. Each decision is an accepted assertion that supersedes the reading, which stays in the graph. The UC-03 snapshots keep the original values.
- **The LCAD layouts gain a discipline and a content type.** See [below](#discipline-and-content-type-of-the-lcad-layouts).
- **Five sheets gain a number:** S101, S201, S202, S301 and S401 (DARR PDF pages 4-8). They still have [no layouts](../docs/data-sources.md#sheets-without-layouts-in-darr).
- **The DARR cover loses its number.** UC-03 had read `G00` from a layout caption, and the cover has no title block. The sheet itself stays.
- **Each layout is also linked with `contains`.** UC-03 links it with `hasLayout`, a sub-property. The UC-01 scale questions read `contains` and run without inference.

The UC-03 linking step was not run again: it used the UC-03 drawing numbers, as its own snapshots record. On the sheets that both use cases number, apart from the cover, the numbers are equal.

The other UC-01 fields, such as people and revisions, are not included.

## Scale questions

CQ 1.4, 1.6 and 1.7 of the UC-01 specification need both use cases. The [queries](queries/) come unchanged from ADIRO checks 4.0.0. The after-review answers for the 890 layouts on the pages in scope were compared with the PDFs, and are recorded as the [expected answers](expected-results/):

| Question | Answers in scope | Compared with the drawings | Status |
| --- | ---: | --- | --- |
| CQ 1.4: What scale applies to a layout? | 847 with their own scale, 43 with none | All 890 agree, after the five corrections | Partially validated |
| CQ 1.6: For which layouts can no scale be determined? | 43 | All 43 print no scale in their own caption | Partially validated |
| CQ 1.7: Which layouts have another scale than their drawing? | 0 | 0 expected | Partially validated |

- **Corrected values.** On LCAD PDF page 38, layouts 37/0 and 37/1 print `SCALE:` with no value, so their scale is now recorded as `NotPrinted`. On page 15, the readings of 14/0, 14/1 and 14/2 also held `ISLAND END`, `ISLAND REAR` and `ISLAND FRONT`, which name the side shown. Before the corrections, CQ 1.4 gave 849 and 41, and CQ 1.6 gave 41.
- **Notes count as a scale.** ADIRO records `NOT TO SCALE` and similar notes as the printed scale, so CQ 1.6 does not return those layouts.
- **Scales printed elsewhere.** Eight of the 43 are parts of a group whose heading prints 1/4" = 1'-0" (LCAD page 17, UCCS page 36), and two on HOLABIRD page 17 have a scale bar only. Neither is recorded as the scale of the layout.
- **No real case.** The four sheets that print a drawing scale have no layouts. So no answer takes the drawing's scale, CQ 1.7 cannot return one, and no layout tests that CQ 1.6 leaves out a layout whose drawing has a scale. The three questions are therefore partially validated.

## Discipline and content type of the LCAD layouts

All 156 LCAD layouts have a discipline and, where an ADIRO class fits, a content type. The other three sets are not classified.

- **Initial values** were proposed by an AI model from the title and image of each layout. Both graphs record them as `Pending`.
- **A person then reviewed all 156** against the drawings, with the initial values in view. The [class review](review/layout-class-review.csv) lists each initial value, the decision and the reviewer's note. Of the 156 layouts, 146 were confirmed and 10 changed, all in the content type. In the after-review graph each decision is an accepted assertion that supersedes the initial one.
- **Schedules are recorded as `Table`,** the ADIRO class that covers them. This applies to the five layouts the reviewer noted as schedules.
- **Two layouts have no content type,** because no ADIRO class fits: a legend (S2.2) and a riser diagram (E1.0). Their decision has the outcome `Inconclusive`.

The class of each value is an `adprov:DetectedType` assertion, so a layout is classified only where the assertion is accepted.

| Question | Query | Expected answer | Before → after review, matched | Status |
| --- | --- | --- | ---: | --- |
| CQ 5.1: Which drawings have a Structural layout? | [cq-5-1.rq](queries/cq-5-1.rq) | [7 sheets](expected-results/cq-5-1.csv) | 0 → 7 | Partially validated |
| CQ 5.2: Which disciplines do the layouts of a project have? | [cq-5-2.rq](queries/cq-5-2.rq) | [7 disciplines](expected-results/cq-5-2.csv) | 0 → 7 | Partially validated |
| CQ 6.1: Which drawings have a Section? | [cq-6-1.rq](queries/cq-6-1.rq) | [12 sheets](expected-results/cq-6-1.csv) | 0 → 12 | Partially validated |
| CQ 6.2: Which content types do the layouts of a project have? | [cq-6-2.rq](queries/cq-6-2.rq) | [6 content types](expected-results/cq-6-2.csv) | 0 → 6 | Partially validated |
| CQ-I 3: Which drawings of project "LCAD Base Station #2" have a layout that is both Structural and a Detail? | [cq-i-3.rq](queries/cq-i-3.rq) | [3 sheets](expected-results/cq-i-3.csv) | 0 → 3 | Partially validated |

What these results do not show:

- **One set only.** The questions are partially validated because the layouts of DARR, HOLABIRD and UCCS have no class, so their drawings are never returned.
- **Circular evidence.** The expected answers were computed from the class review, not from the graphs. They show that the queries and the graphs agree with the review, not how well the initial values were chosen.
- **Sub-disciplines.** CQ 5.1 and CQ-I 3 also accept a discipline below Structural, but none occurs here. CQ 5.2 gives each discipline as recorded, so the Lighting layout is not also counted as Electrical.
