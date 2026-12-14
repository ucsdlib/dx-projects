# Time-Based Analysis: 239302731 PDF Run

This is an estimated time breakdown for the three completed working runs on `239302731.pdf`. It is based on TritonAI Harness run start/completion timestamps and artifact modification times. The current snapshot-request turn is excluded.

## Summary

| Work phase | Elapsed | Main bottleneck |
|---|---:|---|
| Initial analysis and tagging strategy | 13m 03s | Deciding between tagging variants and confirming OCR need |
| Applying approved changes and verifying | 10m 54s | Careful write-and-verify cycle |
| Figure alt-text pass | 36m 22s | Mapping 111 figure nodes and visually grounding many small fragments |
| **Total completed work** | **60m 19s** | |

## Phase Details

### 1. Initial Analysis And Tagging Strategy — 13m 03s

**Start:** 2026-12-11T23:00:29.583Z  
**End:** 2026-12-11T23:13:32.931Z

This phase included copying the source, inspecting the document profile, checking page text, rendering sample pages, running two tagging-engine variants, comparing their tag order, and deciding to OCR pages 25-30 before tagging.

Why it took this long:

- The PDF was a 30-page article with a dense layout and a separate image-only reporting section.
- The assistant did not blindly accept the first tagging result; it compared default and reading-order-off variants against the rendered page order.
- The OCR decision required confirming that pages 25-30 had visible text but no extractable text layer.
- The assistant ended with seven grouped proposals, which was efficient for review but required enough inspection first to be trustworthy.

### 2. Applying Approved Changes And Verifying — 10m 54s

**Start:** 2026-12-11T23:15:10.262Z  
**End:** 2026-12-11T23:26:04.456Z

This phase applied the seven approved proposals, including Tier 1 metadata/catalog fixes, 58 link-name changes, 36 heading retags, and five figure alt-text entries.

Why it took this long:

- The skill intentionally applies only approved values on verified structure elements.
- Link names and figure-panel/axis-label retags required matching rendered content and structure-tree nodes.
- The assistant reran structure inspection, page-text comparison, and PDF/UA validation after the writes.
- Verification is a meaningful part of the time budget; it is what prevents a superficially tagged PDF from being treated as finished.

### 3. Figure Alt-Text Pass — 36m 22s

**Start:** 2026-12-11T23:29:25.014Z  
**End:** 2026-12-12T00:05:47.412Z

This phase handled the remaining 110 figure placeholders after one had already been approved.

Approximate subphases:

| Figure-pass subphase | Elapsed | Artifact evidence |
|---|---:|---|
| Map structure-tree figure nodes to geometry | ~13m | `figure-rects.json` updated at 15:42 PT |
| Generate crops, contact sheets, and overlays | ~13m | Crops and contact sheets updated at 15:42-15:51 PT |
| Visual grounding and drafting alt text | ~9m | `figure-alt-map.json` updated at 16:04 PT |
| Apply, verify, and update manifest | ~1m | `239302731-improved.pdf` and veraPDF output at 16:04-16:05 PT |

Why the figure pass dominated:

- The document had 111 `/Figure` nodes, but many were not clean whole-figure objects. They were small fragments of immunoblots, diagrams, docking models, loading controls, and pathway graphics.
- Page 4 alone contained 51 tightly scoped figure fragments, and page 24 contained 27 nodes.
- Some fragments lacked complete visible labels, so the assistant could not confidently tie each crop to a specific antibody or panel without visual inspection.
- The assistant deliberately used marked-content geometry and rendered crops instead of relying on page order or generic alt text.
- Whole figures and extended-data figures were faster to describe than repeated small assay fragments.

## Insights From The Working Transcripts

1. **Whole figures are easy; fragments are expensive.**  
   Extended Data figures and large diagram summaries can often be described from captions and full-page context. Small cropped fragments, especially immunoblot bands, require more investigation and often end up with crop-level descriptions rather than panel-specific descriptions.

2. **Structure-tree node count is not the same as visual complexity.**  
   The run had 111 figure nodes, but the hard part was not 111 unrelated figures. It was repeated assay components and fragment tags that represented parts of the same visual system.

3. **Geometry extraction is useful but not sufficient.**  
   Marked-content IDs and rectangles let the assistant avoid guessing from page order. But visual inspection is still needed to classify the content as an immunoblot, bar chart, loading control, molecular model, or pathway diagram.

4. **Figure-panel labels are not always part of the crop.**  
   Some small fragments contain the band or graphic but not the surrounding label. That makes automated classification harder and increases reliance on nearby text or broader context.

5. **Contact sheets help, but they are an intermediate solution.**  
   They made the 110-item review tractable, but they were also a symptom that the native proposal interface was not optimized for large fragmented figure sets.

6. **Verification was cheap relative to reasoning.**  
   Once the alt text was drafted, applying the writes and rerunning verification took about a minute. The expensive part was semantic grounding, not mechanical writing.

## Optimization Ideas For Future Development

1. **Build a typed figure inventory before visual inspection.**  
   Group nodes into whole figures, repeated assay fragments, loading controls, diagrams, bar charts, molecular models, and pathway summaries. That would let the assistant spend more time on ambiguous groups and less time on obviously repeated elements.

2. **Use caption proximity to pre-assign fragments.**  
   A first-pass pass should associate each figure node with the nearest caption, panel label, or figure-family block. That could convert many crop-level descriptions into panel-specific descriptions earlier.

3. **Create reusable assay templates.**  
   Immunoblots, bar charts, docking models, and pathway diagrams are repeated in this document. A template such as “Immunoblot showing Pan Kpy signal across [conditions] with [loading control]” could be filled in with panel-specific labels and reduce drafting time.

4. **Persist crop-to-node mappings between runs.**  
   `figure-rects.json`, crop files, contact sheets, and `figure-alt-map.json` should be treated as reusable artifacts. If a run fails or is revisited, the assistant should not repeat visual grounding from scratch.

5. **Group fragmented figures in review.**  
   Instead of presenting 51 tiny fragments as independent items, group related fragments by figure family or assay panel. One representative crop per group plus a structured list of node IDs would improve review quality and reduce reviewer fatigue.

6. **Separate high-confidence and needs-review nodes.**  
   The assistant should label nodes where caption context is strong, nodes where visual inspection is sufficient, and nodes where the description is intentionally broad because the crop lacks identifying text. That would make post-run review more targeted.

7. **Add a dedicated figure-family classifier.**  
   A lightweight model or heuristic classifier could identify figure type from image statistics and nearby text. That would not replace human review, but it could accelerate grouping and template selection.

8. **Make fragment descriptions more precise with surrounding text.**  
   For fragments with no visible label, the assistant could automatically associate the nearest label outside the marked-content rectangle. This is especially useful for immunoblot rows where the label may be outside the image bounds.

## Bottom Line

The mechanical tagging and metadata work was fast. The slow part was semantic grounding for a large, fragmented scientific figure set. Future improvements should focus less on applying alt text and more on pre-classifying figure families, reusing assay templates, and grouping related fragments for review.
