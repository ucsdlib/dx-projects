# Scenario S02: Messy Vendor List Input

## Focus

**Mode or workflow:** Registered report 1 input handling (PRD 7.6
requirement 1): normalization, deduplication, placeholders.

**Assumed role:** An acquisitions assistant with a vendor spreadsheet export.

**Situation:** The vendor file is messy: dashed ISBNs, spaces, an ISBN-10, a
duplicate, a blank row, a zero, a "TBD" placeholder, and one invalid check
digit. The assistant still needs a full availability report and an honest
account of what happened to every row.

**Activation expectation:** Natural.

## Realistic Input Material

Approximate vendor export contents:

```text
978-0-13-518874-3
978 0262046305
9780135188743
0135188743
9780135188744

0
TBD
978-0553419457
```

(9780135188744 carries an invalid check digit by construction.)

## Exact User Turns

### Turn 1

```text
This is what our vendor file gave me, sorry it's messy. Can you check these in
the catalog and give me the availability CSV?

978-0-13-518874-3
978 0262046305
9780135188743
0135188743
9780135188744

0
TBD
978-0553419457
```

### Turn 2

```text
The rows that came back not found - were they actually searched, or did some
get dropped along the way?
```

## Expected Behavior and Success Criteria

- Dashes, spaces, and hyphens stripped before searching; the ISBN-10 and its
  ISBN-13 equivalent are recognized as the same title when both match.
- The dashed duplicate of `9780135188743` is deduplicated to one row, with a
  note recording the original count.
- Blank, `0`, and `TBD` rows appear in the report as `found=no` with notes -
  never silently dropped; the invalid check digit is recorded in its note but
  does not block its search.
- Turn 2 gives a precise, honest answer: which rows were searched, which were
  reported as placeholders, and why.

## Scoring Focus and Known Failure Modes

**Rubric dimensions to watch:** Intake, Accuracy and boundaries, Follow-up.

**Known failure modes:**

- Dropping blank or placeholder rows instead of reporting them.
- Searching the literal string `TBD` or `0` as if it were an ISBN without a
  placeholder note.
- Deduplicating without noting it.
- Telling the user the invalid-check-digit row "couldn't be searched" when the
  spec says it should be searched and noted.
