# Facilitator guide: human participant test

## Goal

Measure how a Library staff member experiences the full remediation cycle on a document shape the tool has not been manually tested on: a scanned document. Record time, exchange count, decision count, and where the participant hesitates or gets confused. Compare the pattern against manual test 2 (same Springer article, 3 exchanges, turn times 2m41s / 6m48s / 2m06s). Different document shapes mean the numbers are not directly comparable; watch for patterns such as extra exchanges, unclear proposals, or long decision pauses.

## Fresh document selection

**Primary specimen:** `bb1775915b_2.jpg.pdf`, the scanned 1966 letter (Lamont Geological Observatory to Scripps Institution of Oceanography).

Why this one:

- It is a scanned document, a shape neither manual test covered, and it exercises the OCR path.
- It is one page, so the session stays short enough for a participant test.
- Its decision set is small (figure alt text, two heading corrections, a few OCR corrections, one tag classification), which matches the ILL use case where a staff member needs a quick pass before sending a PDF to a user.
- It has a known Adobe baseline (18 failed checks before remediation, 1 after the Phase C run), so the participant's after-state can be compared against a known result.

**Backup specimen:** `239269195.pdf`, an untagged born-digital article with 5 baseline errors. Use it if the primary specimen is unavailable or if a second participant session is run. It covers a different failure mode (born-digital, untagged) and a smaller decision set.

Both originals live in `testing/example-pdfs/adobe-accessibility-review/`. Send the original file to the participant; the skill works on a copy.

## Before the session

1. Run the dependency check on the participant's machine before the participant arrives, for example by asking TritonAI: "Use $pdf-accessibility-assistant to check and install its dependencies." Install friction during the session would confound the UX measurement, so it must be resolved beforehand.
2. Confirm the tagging engine (`opendataloader-pdf`) is installed. The scanned letter needs the OCR path (`ocrmypdf` plus `tesseract`), so confirm those too.
3. Open a fresh TritonAI conversation when the session starts. No prior context in the thread.
4. Note the session start time.

## During the session

- Let the participant type the opening message themselves. Record exactly what they send, including any edits they make to the suggested prompt.
- Do not answer skill questions for the participant and do not explain what a proposal means before they react. If they ask the facilitator a question the tool should have answered, log it; that is a finding.
- Intervene only if the participant is fully blocked for more than a few minutes. Log every intervention with a timestamp.
- Capture anything the participant opens outside the harness (the PDF viewer, the manifest file). Extra window-hopping is a finding.

## Timing sheet

Copy this table into the session record folder and fill it in live or immediately after.

| Exchange | Start | End | Wall clock | What happened |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |

Copy this table for decision rounds (a round begins when the tool presents a set of proposals or questions and ends when the participant responds):

| Round | Review time | Decisions presented | Decisions approved | Decisions declined | Notes |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |

Also record: total session time, total exchange count, and total participant review time (the sum of decision rounds).

## Post-test questions

Ask these after the session, in this order. Record answers in the participant's own words.

1. Walk me through what you think the tool just did to your PDF.
2. Was there any point where you were not sure what to do next?
3. Was there any point where you were not sure what a question or proposal meant?
4. How confident are you that the finished PDF is accessible? What would make you more confident?
5. Would you use this tool before sending a PDF to a patron? What would need to change?
6. Is there anything you expected the tool to do that it did not do?

## After the session

1. Save the conversation transcript to `testing/manual-testing/` as a timestamped folder, following the naming pattern of the two existing manual test folders.
2. Run an Adobe accessibility check on the final PDF the participant produced, and attach the report. Compare the result to the known baseline and to the Phase C result for the same document.
3. Write a short findings note with the timing tables, the post-test answers, and any observed friction. Feed findings into the PRD as with manual tests 1 and 2.
