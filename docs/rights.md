# Sources and corrections

This page describes the drawings this repository refers to, what the data contain and how to suggest a correction. [Licensing](../LICENSING.md) gives the terms for our own data, documentation and code.

## Source drawings

The validation uses four bid sets that their hosts have made available online. The drawings belong to their respective owners. This repository gives a link and a SHA-256 digest for each set, and holds no source PDFs, page images or crops.

On 17 December 2026 each PDF was downloaded again from the address in the [catalogue](../sources/drawing-sets.csv), and its digest matched the file used for the validation.

| Set | Host | Host's role | Archived copy |
| --- | --- | --- | --- |
| DARR | Sno-Isle Libraries | Project owner | [18 January 2024](https://web.archive.org/web/20240118075309/https://www.sno-isle.org/wp-content/uploads/sites/90/2022/11/Attachment-B_Darrington-Library-Bid-Set-Drawings.pdf), digest verified |
| HOLABIRD | CAM Construction | Project contractor | [29 June 2024](https://web.archive.org/web/20240629134148/https://www.cambuilds.com/wp-content/uploads/2017/06/MEP-Holabird-Bid-Set-Drawings.pdf), digest not compared |
| LCAD | Lincoln County Ambulance District | Project owner | [26 November 2022](https://web.archive.org/web/20221126083702/https://www.lcad.net/wp-content/uploads/2022/04/LCAD-Base-Station-2-DRAWING-BID-SET-4-20-2022-1.pdf), incomplete capture |
| UCCS | University of Colorado Colorado Springs | Project owner | [9 October 2026](https://web.archive.org/web/20261009223309/https://pdc.uccs.edu/sites/g/files/kjihxj1346/files/inline-files/2021-0525_UCCS%20BID%20SET%20-%20Drawings.pdf), digest verified |

## What the data contain

- **From the title blocks (UC-01):** drawing numbers, titles, scales, project names and issue dates; revision codes, dates, stages and purposes of issue; and the initials printed in the drawn, checked and approved by fields.
- **From the drawings (UC-03):** drawing numbers, layout numbers, titles and scales, the text of drawing references, and the position of each item on the page.
- **From the catalogue:** project and package names, file names, links and digests.
- **From the review:** the discipline and content type of the LCAD layouts, decisions, notes and the assertions they replace. Reviewers are identified only by anonymous identifiers.

The graphs cover all 370 sheets of the four sets. The [drawing source guide](data-sources.md#drawing-sets-in-the-paper) explains which sheets each evaluation uses.

## What the data do not contain

- Names of people in full. People appear only as the initials printed in the drawn, checked and approved by fields. A value read from another field is given as `[withheld]`.
- Seals, stamps, signatures and contact details.
- Other title-block text, and the configuration of the extraction.

## Corrections

To suggest a correction or ask for content to be removed, write to [tianyang.huang@burohappold.com](mailto:tianyang.huang@burohappold.com) with the drawing set, the PDF page and the content concerned. Changes are recorded in the [change history](../CHANGELOG.md).
