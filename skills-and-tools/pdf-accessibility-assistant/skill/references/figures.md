# Complex Visuals and Figures

Use this reference whenever the tagged tree contains more `/Figure` nodes than visually meaningful images. The number of `/Figure` tags is not the number of figures to describe. It may include fragments, panels, repeated components, loading indicators, icons, or parts of a single composite visual.

## General Model

Classify a visual group on three orthogonal axes:

1. **Structural role:** whole visual, composite visual, component of a composite, inset or detail, legend or label, logo or navigation graphic, decorative or artifact, unresolved.
2. **Content family:** data graph, diagram, map, photograph, illustration, icon, text-as-image, mixed, unknown, or a document-specific label.
3. **Informational relationship:** primary information, supporting context, repeated series member, comparison or control, navigation or identity, decorative, unresolved.

Use document-specific vocabulary only in the draft, grouping notes, and manifest. Do not build the review model around one domain. The same framework applies to scholarly articles, maps, scanned books, newspapers, pamphlets, catalogs, posters, and archival plates.

## Inventory First

Before drafting alternatives, build a figure inventory:

```sh
python3 scripts/figure_inventory.py working.pdf figure-inventory.json \
  --layout-json opendataloader.json
```

The script is read-only. It records each `/Figure` node, page, current `/Alt`, parent path, marked-content references, and image placement rectangles when pikepdf is installed. The optional opendataloader JSON supplies additional image geometry and caption/label text.

Then group raw nodes into **visual units**. A visual unit is the smallest complete illustration the document presents for interpretation: a whole figure, a labeled panel, an independent map, a photograph, a chart, or an inset. A fragment is part of a visual unit and is not automatically a separate figure.

Use every available signal:

- caption proximity and repeated visible labels;
- bounding-box overlap, adjacency, and gaps;
- parent structure-tree containment;
- repeated image dimensions, colors, or components;
- direct visual inspection of the rendered page or crops;
- document text that explains the visual's purpose.

Record confidence and evidence. If two plausible groupings are equally grounded, leave the group unresolved and ask the user.

## Caption-First Sufficiency

Associate each visual unit with its printed caption before drafting. Then judge the caption:

- **Sufficient:** the caption communicates the same essential information as the visual, including the relevant finding, comparison, location, action, or interpretation. Reuse or lightly clean the caption as the principal alternative.
- **Needs supplementation:** the caption names or locates the visual but omits essential information. Keep the caption as the base and add only the missing information grounded in visible labels, surrounding text, or direct visual inspection.
- **Needs judgment:** the document does not provide enough evidence to determine the essential information. Ask rather than invent.

Sufficiency is not determined by length or by the presence of the words "Figure" or "Plate." A short caption can be sufficient; a long caption can still omit the visual's key information.

## Drafting

Draft alternatives at the visual-unit level. Prefer:

1. one whole-unit alternative when the visual has one essential message;
2. panel-level alternatives when a composite visual contains distinct information;
3. family-level alternatives for repeated series members, with visible labels and conditions;
4. concise role-specific child descriptions for fragments that must remain in the tree.

Do not use descriptions such as "cropped part of Figure 2" as a principal alternative. They are acceptable only as deliberately concise child descriptions when the whole visual unit already has a complete alternative, and the manifest must disclose that tradeoff.

Never assign identities, conditions, controls, findings, or trends from pattern matching alone. Every draft must be grounded in the caption, surrounding text, visible labels, or direct visual inspection.

In best-effort autonomous batch mode, caption fallback is used only when no confident full description can be produced. The fallback must be the actual printed caption or an honest unavailable statement, and the per-document report must disclose the limitation. It is not treated as a sufficient description.

## Fragmented Trees

The ideal structure has one `Figure` per visual unit and child elements only when they carry distinct semantic value. Moving or removing `/K` children is Class C structural surgery and belongs in the Acrobat handoff or source-document path.

For the in-place path, preserve the tree and use Class B string writes. Map approved group descriptions to all affected `/Figure` nodes. Record the node IDs in the manifest. For a fragmented whole visual, explain the limitation in the review rather than implying that filled child tags reproduce the ideal structure.

## Grouped Review

Present grouped proposals, about five at a time, with the representative crop, contact sheet, or page render. One proposal may cover several raw nodes. Approval applies to the named group and all mapped nodes. A user can override one panel without invalidating the rest.

Track decisions as groups, not raw fragments. Keep a "high-confidence" batch and a separate "needs your judgment" list. Unresolved groups remain individual proposals or Tier 3 questions.
