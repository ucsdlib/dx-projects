# Corpus Profile: testing/example-pdfs (2026-12-08)

Profiled with pypdf 6.19.0 on 2026-12-08. IDs (239xxxxxx) appear to be library system identifiers; treat these as real collection specimens, not synthetic fixtures.

| File | Pages | Producer/Creator | Tagged | StructTreeRoot | Lang | Forms | Text layer | Corpus role |
|---|---|---|---|---|---|---|---|---|
| 239266096.pdf | 12 | none | No (MarkInfo absent) | **Present** | missing | yes | OK | Partially-tagged edge case: structure tree without MarkInfo |
| 239269195.pdf | 1 | Springer / iText 5.3.5 | **Yes** | Present | missing | yes | OK | Tagged single-page specimen |
| 239302731.pdf | 30 | Springer | No | Absent | en-US | yes | OK | Untagged born-digital article |
| 239302742.pdf | 3 | Springer | No | Absent | en-US | yes | OK | Untagged short article/letter |
| Shah Z 120726.pdf | 15 | Microsoft: Print To PDF | No | Absent | missing | no | OK | Printed-to-PDF; no source app; hard remediation case |

## Corpus coverage vs. PRD evaluation plan (section 9)

- Covered: untagged born-digital (x3), tagged (x1), partially-tagged edge (x1), no-source-app printed (x1).
- Missing: scanned/image-only specimen (needed for the OCR path test), complex-table-heavy specimen.
- Action: request or create a scanned specimen; check Springer PDFs for table-heavy pages during testing.

## Environment notes

- pypdf emits fontTools warnings on the Springer PDFs' embedded CFF Type1 fonts. fontTools (MIT) is a candidate small declared dependency to improve text extraction; add to the dependency policy if extraction quality matters during testing.

## Additional specimen added 2026-12-08 (B4 verification)

| File | Pages | Producer/Creator | Tagged | StructTreeRoot | Lang | Forms | Text layer | Corpus role |
|---|---|---|---|---|---|---|---|---|
| bb1775915b_2.jpg.pdf | 1 | macOS Quartz/Preview | No | Absent | missing | no | **None** | Scanned/image-only specimen for OCR path (B4) |

- Single embedded image (RGB, 583×768 px); modest resolution but cleanly legible.
- Tesseract smoke test (psm 3): coherent structured output; minor character-level errors (e.g. "Gould" for "could", signature name partially garbled). Good enough to exercise the OCR pipeline without being trivially perfect — appropriate difficulty for B4.
- Title metadata is "bb1775915b_2.jpg" (filename artifact), itself a testable finding.
- Letter content: 1966 correspondence, Lamont Geological Observatory to Scripps Institution of Oceanography. Collection-item context fits the library use case.

| bb77264071_1.pdf | 71 | Adobe Acrobat Pro (64-bit) 24 Paper Capture Plug-in | No | Absent | missing | no | Partial (poor quality) | Scanned musical notation / hymnal for B9 OCR quality threshold |

- 71 pages, 14 MB. Every page is a single full-page scanned image. OCR layer exists (from Adobe Paper Capture) but musical notation glyphs garble into random characters while lyrics partially survive. Tests the skill's ability to recognize when OCR quality is insufficient to proceed safely.
- Content: Spanish hymns and marches, 1942 Madrid (Ediciones de la Vicesecretaría de Educación Popular). No title metadata set. Collection-item context fits the library use case.

## Coverage update

- Filled: scanned/image-only specimen (B4 OCR path) — **covered**.
- Filled: complex-table-heavy specimen — Shah Z 120726.pdf has Tables 1-4 with spanning headers, grouped rows, and numeric data — **covered**.
- Added: musical notation specimen (bb77264071_1.pdf) for B9 OCR quality threshold — **covered**.
