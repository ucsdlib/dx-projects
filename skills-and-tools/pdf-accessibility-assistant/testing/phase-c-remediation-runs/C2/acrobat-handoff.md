# Acrobat Handoff Package - Run C2 (239266096.pdf)

Base file for the rebuild: [working-approved.pdf](working-approved.pdf) (already tagged, Tier 1 metadata applied, alt values applied). All structural values below were approved by the reviewer on 2026-12-09 (see [decisions.md](decisions.md)) and are NOT applied in-PDF because structural tag editing is outside this toolchain's proven capabilities.

Licensing-notice record (per reviewer standing policy, retained here so the information stays retrievable after artifacting): every page of this PDF carries the printed notice "Principles of Bioseparations Engineering Downloaded from www.worldscientific.com by UNIVERSITY OF CALIFORNIA @ SAN DIEGO on 12/08/26. Re-use and distribution is strictly not permitted, except for Open Access articles."

## H1 - Title page (p.3) heading corrections (approved, proposals 1)

- Retag the /H2 element containing "World Scientific" (publisher logo text) as /P.
- Retag the /P element containing "PRINCIPLES OF BIOSEPARATIONS ENGINEERING" as /H1.

## H2 - Running header (p.4) (approved, proposal 2)

- Mark the /H3 element containing "PRINCIPLES OF BIOSEPARATIONS ENGINEERING" as an artifact (it is the running header; headers on pp. 4, 8, 10-12 were already artifacted by the tagging engine).

## H3 - Dedication (p.5) (approved, proposal 3)

- Retag the /H1 element containing "To my wife, Sutapa" as /P.

## H4 - Page numbers (approved, proposal 4)

- Mark the /P elements containing the page numbers "vii" (p.6), "ix" (p.7), and "xi" (p.9) as artifacts.

## H5 - Access-notice band, pp. 1-3 (approved, proposal 5, standing policy)

- Mark as artifacts the /P elements containing the two notice lines on each of pages 1-3: "by UNIVERSITY OF CALIFORNIA @ SAN DIEGO on 12/08/26..." and "Principles of Bioseparations Engineering Downloaded from www.worldscientific.com". (The same notice on pp. 4-12 is already artifacted.)

## H6 - Page 1 reading order (approved, proposal 9)

- After H5, the surviving p.1 tree is Figure -> H1. Reorder so the H1 ("PRINCIPLES OF BIOSEPARATIONS ENGINEERING") is read first, then the cover Figure (background scan).

## H7 - Decorative figures pp. 2-3 (recommended, follows from approved decisions 4/6)

- The reviewer classified the blank-page and title-page scans as decorative and approved empty alt. In the Acrobat rebuild, the clean way to express this is to remove both Figure elements from the tag tree (mark the underlying scans as artifacts). This also clears the two veraPDF 7.3-1 failures that the empty /Alt values introduced. If the reviewer prefers to keep the Figure elements, keep the empty /Alt values as applied.

## Fonts (pre-existing, not fixable by this toolchain)

- Embed the font programs for Times-Roman, TimesNewRoman, and Times-Bold (6 instances; veraPDF 7.21.4.1 t1). After the rebuild, re-run veraPDF: expected result is 0 failed rules if H7 is applied, else 1 rule / 2 checks.

## Screen-reader spot checks

- VoiceOver (macOS) or NVDA (Windows): cover page (title first, then cover alt), title page, preface, one contents page. Never certify from Preview.app.
- Confirm the notice band is skipped and remains visually present.

## Final state expected after rebuild

All approved decisions applied; veraPDF PDF/UA-1 0 failed rules (fonts embedded, decorative figures artifacted); the document remains "aligned with the checks run" - human review of the rebuild output is still required before it is considered accessible.
