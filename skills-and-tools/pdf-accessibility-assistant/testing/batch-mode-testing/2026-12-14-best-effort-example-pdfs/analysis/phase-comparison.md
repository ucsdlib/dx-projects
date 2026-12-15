# Phase C Interactive Mode vs. Batch Mode

## Scope

This compares the five PDFs that did **not** complete in the 2026-12-14 fresh-session batch test with their Phase C interactive remediation runs. The comparison is directional, not a controlled benchmark: Phase C used scripted human decisions and allowed OCR/tagging paths that batch mode deliberately did not.

## Per-Document Comparison

| Specimen | Phase C run | Phase C outcome | Recorded Phase C wall clock | Batch outcome | Recorded `batch_process.py` time |
|---|---|---|---:|---|---:|
| `239302731.pdf` | C1 | Reached/nearly reached PDF/UA-1; 109 figure drafts and 63 link names applied | 18m 59s across recorded segments | blocked: ambiguous reading-order evidence | 13.890s |
| `239266096.pdf` | C2 | Reached/nearly reached PDF/UA-1; cover alt applied; structural items sent to Acrobat handoff | 7m 29s across recorded segments | blocked: ambiguous reading-order evidence | 1.041s |
| `Shah Z 120726.pdf` | C3 | Reached/nearly reached PDF/UA-1; one figure alt applied; structural items sent to Acrobat handoff | 5m 52s across recorded segments | blocked: ambiguous reading-order evidence | 2.090s |
| `bb1775915b_2.jpg.pdf` | C4 | OCR, tagging, Tier 1, approved alt, and heading retags; reached/nearly reached PDF/UA-1 | 3m 15s across recorded segments | blocked: image-only; no unattended OCR | 0.000s |
| `239269195.pdf` | C5 | Facade tree discovered and corrected through a second tagging/verification round; reached/nearly reached PDF/UA-1 | ~9 minutes (two review rounds) | quarantined after verification: three unreachable figure placeholders | 0.722s |
| `bb77264071_1.pdf` | C7 | Correct refusal; metadata-only improvement; notation and OCR quality withheld from structure work | 2m 06s across recorded segments | blocked: image-only/OCR-quality concerns | 2.388s |

## What The Difference Shows

1. **Batch mode is much faster because it is doing much less.** Its recorded times are not comparable to Phase C because it stopped at ambiguous tagging, OCR, or unreachable figure nodes rather than completing the full interactive remediation path.
2. **Interactive mode was more productive for ambiguous untagged scholarly PDFs.** Phase C resolved or recorded decisions for four of the five batch-incomplete born-digital/scanned items. Batch mode held all four.
3. **The image-only PDF is the clearest policy gap.** Phase C's OCR-and-tag path produced a useful candidate. Batch mode refuses OCR by design and therefore could not start.
4. **The hymnal shows why some refusals remain correct.** C7's OCR layer and notation quality were too poor for safe structure work. This is not the same class of failure as the four ambiguous-layout holds.
5. **The current batch failure boundary is too coarse for document-delivery use.** It fails the whole document when the reading-order variant is ambiguous, rather than isolating the uncertain structure decision.

## Human-Approval Insight

The Phase C reviewer did more than blindly accept every draft in a few places, especially decorative/meaningful calls, OCR quality, and the C5 facade-tree correction. But much of the work was still "approve the tool's grounded recommendation." That means a batch mode can approximate the useful part of that workflow for low-risk, grounded, verifiable writes if it discloses that the writes are provisional and pending review.

The important distinction is not "human yes" versus "no human." It is:

- **Rubber-stamp approval adds accountability, but little independent judgment** when the tool already has grounded evidence and verification.
- **Human review adds real value** when the tool cannot ground a value, when a semantic classification is genuinely ambiguous, or when automatic output fails verification.

So the next batch design should separate three behaviors instead of failing whole documents:

1. Apply confident, grounded, verifiable writes.
2. Make a disclosed, provisional choice where the tool has a reasonable candidate but would normally ask a human.
3. Hold only the genuinely ungrounded or unverifiable semantic decisions, with a clear per-item handoff.

For the four reading-order holds, the most likely improvement is a best-effort fallback that can select and apply a tagged candidate, record the variant and evidence, label the result as assistant-improved and pending review, and keep the reading-order issue in the status note. For the image-only letter, a separate quality-gated OCR path would be needed before batch mode can match C4.
