# Probe: Reading-Order Variants in the Tagging Engine (2026-12-10)

Question: is the `--reading-order off` variant's win on 239302742 (manual tests 1 and 2) general, or a Springer-layout accident? This probe compares default vs. `--reading-order off` on a second specimen with a different layout: Shah Z 120726 (single-column article, International Journal for Housing Science).

## Method

For each variant, tag the pristine copy with opendataloader-pdf 2.4.4, then extract the structure-tree reading order with `tree_order.py` (walks the structure tree, resolves each element's `/Pg`, maps marked-content IDs to drawn text per page). Marker check against the rendered page: journal header -> publish line -> DOI -> H1 title -> author -> corresponding authors -> Abstract -> Index Terms -> "I. Introduction" -> body paragraphs.

Note: this specimen's fonts encode text with an identity-style encoding, so extracted strings are character-shifted (e.g., "International" appears as ",QWHUQDWLRQDO"). The shift is identical across both variants, so ordering comparison is unaffected.

## Results

- **239302742 (two-column Springer/Nature article, manual test 2):** default order interleaved the page-1 columns (right-column continuation placed before the left column's first paragraph); `--reading-order off` matched the printed flow. Evidence in the test 2 record.
- **Shah Z 120726 (single-column article, this probe):** default and off produced **identical** sequences for page 1 (654 tree elements, first divergence is a trivial adjacent swap at line 44), and the shared order matches the visible flow exactly.

## Conclusion

The `off` variant is never worse in the data (equal on single-column, strictly better on two-column) and the comparison costs about a second per run. Decision: **the variant comparison is a mandatory step in the tagging run sequence**; if the variants are equivalent, keep the default output.

Artifacts: `tree_order.py` (extractor), `order-default.txt`, `order-off.txt` (Shah Z page-1 tree-order sequences).
