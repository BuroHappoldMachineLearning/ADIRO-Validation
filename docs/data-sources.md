# Drawing sources

The [drawing-set catalogue](../sources/drawing-sets.csv) identifies the PDF copies used to check UC-03 (UC-DRN). Each bid set is represented as one drawing package. The catalogue supplies the project and package names. The source PDFs and image crops are excluded from this repository.

## Drawing sets in the paper

Use the repository code to select a directory in [UC-03/data](../UC-03/data/) or a row in the [catalogue](../sources/drawing-sets.csv). The last two columns distinguish the sheets in the Drawing Reference Navigation (UC-DRN) snapshots from the drawings evaluated for Title-Block Search (UC-TBS) in Section 5.1.

| Paper | Repository | Project | Host of the matching copy | UC-DRN sheets | UC-TBS drawings |
| --- | --- | --- | --- | ---: | ---: |
| DS01 | DARR | Darrington Library Tenant Improvements | Sno-Isle Libraries | 40 | 39 |
| DS02 | HOLABIRD | Holabird Academy replacement | CAM Construction (contractor) | 149 | 138 |
| DS03 | LCAD | LCAD Base Station #2 | Lincoln County Ambulance District | 48 | 48 |
| DS04 | UCCS | UCCS Cybersecurity & Space ISAC Expansion | University of Colorado Colorado Springs | 133 | 106 |
| **Total** | | | | **370** | **331** |

The UC-03 snapshots cover all 370 sheets in each review state. They retain the available annotations for the 37 sheets on DS02 pages 129–130 and 136–144 and DS04 pages 93 and 109–133, including layout titles and supporting text, identifiers, scales, bounding boxes, reference links and review history.

The UC-01 graphs also cover these 37 sheets, with their drawing numbers, titles and issue dates. Seventeen of the 26 DS04 sheets also have revisions. The review of revisions covered the 331 drawings in the evaluation, so the revisions on these 17 sheets are given as extracted: they are not a complete list, and some have no date. No reported answer depends on them.

The UC-TBS issue-date comparison excludes those 37 sheets and the two cover sheets on DS01 and DS04, leaving 331 drawings. Use the complete UC-DRN snapshots to reproduce Section 5.3.

## Match paper identifiers to RDF instances

In Listings 1.3 and 1.4, expand `drn:` to `https://example.org/uc03#` and replace the paper code within the identifier with its repository code. Keep the rest of the identifier unchanged.

| In the paper | In the UC-DRN graph |
| --- | --- |
| `drn:ref/DS02-p0003-t758-c0-5-M-5-2` | `https://example.org/uc03#ref/HOLABIRD-p0003-t758-c0-5-M-5-2` |
| `drn:layout/DS02/16/1` | `https://example.org/uc03#layout/HOLABIRD/16/1` |

For example, the symbol on M-1.1 is on PDF page 4 and the layout on M-4.2 is on PDF page 17. The internal indices in these IRIs start at zero. For a source check, follow the drawing's `admeta:isOnPage` link and read the one-based `adprov:pageNumber`.

## Check a source copy

1. Look up the set code in the catalogue. The `source_page` column gives the host page and `pdf` gives the direct download address.
2. Compute the SHA-256 digest of the downloaded file. For example, run `shasum -a 256 drawing.pdf` on macOS or `sha256sum drawing.pdf` on Linux.
3. Compare the digest with `sha256`. The `catalog_sha256` column preserves the separate catalogue value. If the values differ, use `sha256` to identify the bytes used here.
4. For a matching copy, use the one-based PDF page in the evidence records. A sheet identifier such as A9.3.1 is printed on the drawing and can differ from its position in the file.

The links describe copies reacquired and matched by digest. They do not establish the address used at extraction time. The HOLABIRD copy is hosted by the project's contractor. A source host and a drawing author have different roles.

## Match sheets across use cases

Use the validation PDF digest and one-based PDF page as the join key. Check coverage in both directions before importing title-block fields. Six UC-03 sheets lack a drawing identifier. Printed identifiers can also recur across sets. UC-01 covers the same 370 pages: the [page comparison](../scripts/compare_pages.py) matches every page of the four sets, and the [identifier mapping](../UC-01/review/uc03-identifier-mapping.csv) pairs the IRIs of both use cases. The drawing identifiers agree on 363 sheets. The six that differ are all in DARR: the cover (PDF page 1) and the five structural sheets below. The [joined graphs](../integrated/README.md) use the UC-01 numbers for every sheet.

A matching file digest establishes file identity only. [Sources and corrections](rights.md) lists the archived copies and gives a contact, and [Licensing](../LICENSING.md) explains what the licences cover.

### Sheets without layouts in DARR

Layout detection did not cover five DARR structural sheets: S101, S201, S202, S301 and S401 (PDF pages 4-8). Their text is drawn as vector outlines, so these pages have no text layer to read. The UC-03 graphs keep the five sheets but record no layouts and no drawing number for them. An absent layout there means that the sheet was not examined, not that the drawing shows none. Questions about layouts, including their scales, therefore leave these five sheets out. UC-01 does cover them: their drawing numbers were read on the rendered page.
