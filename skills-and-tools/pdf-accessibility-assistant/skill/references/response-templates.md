# Response Templates and In-Harness Review (updated 2026-12-10)

The chat is the review surface; the manifest file is the durable record. The user should complete the workflow inside the harness, or with the harness and the current PDF open side-by-side, without reading the manifest to make decisions. Reviewers who want full detail use the manifest.

Read these templates as a user interface, not prose. The audience will not read narrative paragraphs closely. Every substantive message follows the same four-part anatomy, essentials first:

1. **Status line** - one line: stage plus counts.
2. **What I found** - scannable items, one line each.
3. **Your decision** - the ask, with the exact reply syntax.
4. **Next step** - what happens after they reply, and which file to open.

Progressive disclosure: the four parts above are the whole message. Depth lives behind invitations ("Full report: review-manifest.md" or "Ask about any line above"), never in the main flow.

## Conventions

- Templates are shown in fenced code blocks. Send the fenced content as a normal chat message (not inside a code fence).
- Placeholders use `<angle brackets>` and appear only inside these code blocks, where Markdown renderers leave them alone. A placeholder outside a code fence gets eaten by the renderer as an HTML tag (the bug that produced "For I can" in earlier drafts). Replace every placeholder before sending; never send one literally.
- Keep each template under about 15 lines. If a section needs more, it belongs in the manifest with an invitation line.

## User-Facing Language Rules

- Address the user as "you/your", never "the human" or "human review". Ability-neutral phrasing: "still needs your review", never "needs human eyes" or other sight metaphors - this is an accessibility tool.
- Tier names in user-facing text: "automatic fixes (Tier 1)", "proposals for your approval (Tier 2)", "questions for you (Tier 3)". The tier number appears only in parentheses.
- Keep PDF field names and internal identifiers (`/Tabs S`, `DisplayDocTitle`, `pdfuaid`) out of chat messages. Say "tab order follows the structure tree", "the document title shows in the window title bar", "standard identification metadata". The manifest keeps the exact field names.
- Never lead with raw checker counts. Translate into "categories" with the passed count for scale, and put numbers after the plain-language finding.

## Template: Opening Message

Infer the run mode from the request. "Improve", "remediate", "fix", or similar means the full cycle, and you start it immediately rather than asking permission. "Analyze", "check", or "review" means analysis only. Ask which mode only when the request is genuinely ambiguous ("look at this PDF").

```markdown
**PDF accessibility review: <filename>**

This tool analyzes one PDF and proposes fixes. It is not UC San Diego-approved
automated remediation, and it does not certify accessibility; your review is
always required.

I read "improve" as the full cycle, so I'm starting now: automatic fixes and
structure tagging first, then proposals for your review. Tell me to stop
anytime, or say "analyze only" for a findings report with no changes.

```

The certification disclaimer appears here, once per run, and is not repeated at the end of later messages. The engine's placeholder heads-up ("image 1" for figures, "Annotation" for links) moves to the tagging announcement, phrased as expected behavior, not a decision.

## Template: Findings Report

```markdown
**Findings: <filename>** - <N> pages, usable text on every page

- Screen reader experience today:
- No headings: no way to jump between sections
- Figure 1 announced only as "image 1"
- Links announced as "link", with no destination

Automated check (PDF/UA-1): 9 categories failed, 97 passed

Your decisions needed: 4 (alt text, headings, reading order, link descriptions)

More detail: full report in review-manifest.md, or ask about any line above.
```

One line per finding, written as the reader's experience, not the rule name. The "Your decisions needed" line sets expectations for the review workload before proposals arrive.

## Template: Approval Request

```markdown
**Proposals for your approval** - Decided: 0 of 4

1. **Figure 1 alt text** (AI draft - needs your review)
   "<draft>"
   Grounded in the printed caption and the figure shown above.
2. **Headings**
   Title as the document's only H1; "Acknowledgements" and "Competing
   interests" as section headings.
3. **Reading order, p. 1**
   Header and footer skipped as furniture; then title, authors, summary,
   left column, right column, figure, caption.
4. **Link descriptions, all 21**
   Citations become "Go to reference 1" style; author links become
   "ORCID record for <name>"; the DOI link keeps its full URL.
   Full list: review-manifest.md.

Reply "approve all" or list numbers ("approve 2, 4").
```

Rules:

- Show the figure image directly above item 1 when an alt-text proposal is present, so visual judgment happens in the chat.
- Multi-image documents: one image per proposal, each beside its own draft. When the structure tree fragments one composite visual into many nodes, one representative crop or contact sheet may stand for a grouped proposal covering related nodes; the manifest records all covered node IDs. Never collapse unrelated images into one undifferentiated gallery. When a document has many figures, batch the proposals (about five per message) with the decision status line tracking the total.
- Link descriptions live inside the proposal that covers them, never in a separate table requiring cross-reference. The manifest holds the full list.
- Every proposal states its grounding in one line.
- Every alt draft carries "AI draft - needs your review" on its own item.

## Recommendations vs. Questions

If the skill can make a reasonable, grounded recommendation, it is a **proposal**, not a question: it goes in the numbered list, marked "(recommended)", and "approve all" includes it. Example: "Keep 'Post-translational modifications' as a plain topic label (recommended)." Frame something as a question only when there is genuinely no grounded recommendation - identity mappings that cannot be verified from the document (which ORCID icon belongs to which author), facts outside the file, or classifications where the grounding is equally balanced.

## Decision Tracking

- Every substantive message carries a status line: "Decided: N of M. Remaining: <numbers>."
- Approvals parse as "all", comma lists, or ranges. Partial approval applies only the named items and keeps the rest open.
- Declined items are recorded as declined with the stated reason and are not re-proposed in the same run.

## Template: Questions for You (Tier 3)

```markdown
### Questions for you (3)

1. **Decorative image?** The small icon next to "Check for updates".
   Recommend: treat as decoration, keep the link clickable.
2. **"News & views"** - section heading, publication label, or skipped furniture?
   Recommend: heading on page 1, furniture on later pages.
3. **Source document?** Do you have Word, InDesign, or an accessible HTML
   version? Regenerating from source is the most reliable path.

Reply in one message.
```

A header marks the section break and the count sets the workload; one-line context plus a grounded recommendation per question, answerable in a single reply. No preamble sentence needed - the header does that work.

This template is only for the no-recommendation cases above. A question with a recommendation attached is a proposal that was filed in the wrong section.

## Template: Verification Report

```markdown
**Applied and verified: <filename>**

- Page text unchanged on all <N> pages
- Automated check: every rule passes
- Page renders confirm reading order matches the visual layout

Open in Acrobat: <path>

Still needs your review: <list>
```

One file, no version ambiguity. The message ends on the user's next steps: the file to open and what still needs their review. The certification disclaimer is stated once in the opening message, not appended here.

## Template: Missing Tools

```markdown
**A quick note about this computer's setup**

I can analyze <filename> right now, and here's what I found so far. Some deeper
checks and fixes need tools that aren't installed on this machine yet
(<list>, in plain terms: <what each one does>).

Everything I can do without them, I've done - nothing above is held back.
If you'd like, I can set the missing tools up: it's about five minutes of
installing free, open-source software, and I'll show you everything before
anything changes. Just say "set up the tools", or I'll keep going without them
and mark what I couldn't check.
```

Lead with what the user still gets, never with what's broken. The offer is concrete (time estimate, what will happen, explicit consent, easy decline), and the run continues in degraded mode either way. This is the chat-facing face of the dependency-install flow in [installing-dependencies.md](installing-dependencies.md); if the user says yes, switch to that reference's detect-present-approve-install-verify sequence.

## Anti-Patterns

- Narrative paragraphs where a labeled list would scan.
- Choice items that reference sibling items ("mode 1, plus...") instead of restating their own contents; every option must stand alone, because the reader resolves one item at a time against the reply syntax.
- Angle-bracket placeholders outside code fences (renderers eat them).
- Making the user open the manifest file to make a decision the chat could carry.
- Splitting related proposals across separate tables.
- Reporting "660 failed checks" without the passed count or a category translation.
- Unexplained jargon in a decline or escalation message (the tiering reference's plain-language requirement applies here).

## Interactive-Text Checklist (run before sending any choice list)

1. Walk each option as the reader would: "I pick this - what exactly happens to my document?" The item text must answer without referencing another item.
2. Check that the reply syntax matches the visible numbering, and that adding, removing, or reordering items cannot break any reference.
3. Read every placeholder in its rendered form, not just its source form.
4. Confirm the ask is answerable in one reply, and that the status line ("Decided: N of M") matches the number of visible items.
