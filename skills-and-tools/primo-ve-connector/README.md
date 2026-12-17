# Primo VE Connector

Exploratory data-utility skill for the TritonAI Harness that connects to UC
Library Search (UC San Diego's Primo VE catalog). It runs vetted report
formats, helps library staff explore what the catalog can do, and turns
recurring exploratory workflows into new registered reports. The first
registered report answers, per ISBN: **Do we have this title at UC San Diego?
Elsewhere in the UC system? Through libraries beyond UC?**

## Status

**MVP candidate for controlled stakeholder testing**, not a production tool.
v0.2.1 has completed automated testing of its core ISBN report and the
large-exploration proposal/pilot behavior. Human stakeholder testing is the
next gate. The POC exists to show stakeholders what catalog data is reachable
and to help them define the report formats they actually need. See
[PRD.md](PRD.md) for scope, decisions, and the open-questions list.

## How It Works

The connector has three modes:

1. **Registered reports** - vetted formats with defined inputs, outputs, and
   verified methods. Currently registered: the ISBN availability report.
2. **Exploratory catalog work** - for anything not yet registered, the
   connector helps you explore: it learns your goal, explains what the catalog
   can and cannot provide, proposes a method, and runs it with the method and
   limits documented. Catalog-sourced data and model judgment stay clearly
   separated in every output.
3. **Report request packages** - after a successful exploration, the
   connector can package the workflow (.md spec plus a sample CSV and query
   log) for Library IT to register as a supported report in a future version.

For a large exploratory request, the connector first proposes the scope and
count, then offers a 50-100 row pilot, a narrower scope, or an explicitly
approved full run. Long runs keep query logs, raw responses where practical, a
status file, and resume support.

## First-Time Setup

Most staff testers need two things: access to TritonAI Harness and an API key
for UC Library Search. You do **not** need to write code or run any of the
commands below to test the connector.

### 1. Get a key from the ILS Manager

Contact the Library's ILS Manager and ask for:

> A Primo VE Search API key for UC Library Search, to use with the
> `primo-ve-connector` skill in TritonAI Harness.

Explain the purpose in one or two sentences, such as stakeholder testing of
catalog availability reports. Please request all keys and API-access questions
through the ILS Manager. Do not sign up through the Ex Libris Developer
Network.

The ILS Manager may give the key a descriptive label such as
`primo_skill_testing`. That is fine. That label is only for tracking the key
on the library side.

### 2. Add the key to TritonAI Harness

When you receive the key value, do not paste it into a chat conversation.

1. Open TritonAI Harness.
2. Go to settings and find the environment variables section.
3. Choose **Add variable** or the equivalent button.
4. In the **Name** box, type exactly:

   ```text
   PRIMO_API_KEY
   ```

5. In the **Value** box, paste the key value exactly as the ILS Manager gave
   it to you.
6. Save the setting.
7. Start a **new Harness session**. An existing conversation will not reliably
   pick up the new key.

An environment variable is a secure setting the Harness can use without
displaying the value to other people in the conversation.

### 3. Check that it works

In a new Harness session, invoke the connector with a small test. A good
first message is:

> $primo-ve-connector Look up this ISBN in UC Library Search and tell me where
> we have it: 9781595586438.

If the key is present and accepted, the connector will run the lookup and
produce a short report. If the key is missing, the connector will tell you and
help you set it up. If the connector says the key was rejected, contact the
ILS Manager; do not re-paste the key value into the chat.

## How To Use It

Start a new session in TritonAI Harness and invoke `$primo-ve-connector` in
your first message. You can then ask in ordinary language.

Useful starter prompts:

> $primo-ve-connector Here are 40 ISBNs - which do we have at UCSD, elsewhere
> in UC, or through non-UC libraries? Give me a CSV.

> $primo-ve-connector I want a list of new food-history books we have cataloged
> since 2022. What can you do?

> $primo-ve-connector What can this connector do?

For a larger exploratory request, the connector should first explain what the
catalog can and cannot do, propose the method, and offer a small pilot before
running anything large. You can say:

> $primo-ve-connector Yes - run that 100-row pilot.

When the connector finishes, it will provide links to a CSV and other evidence
files. You can open or download the CSV from the link. If it says a run was
interrupted, it should say how many rows were completed, what coverage was
reached, and what remains.

## Known Boundaries To Remember

- The connector reads catalog data only; it never writes to the ILS.
- UC Library Search does not provide circulation history or last-checked-out
  dates. Those require Alma Analytics or another circulation report.
- Simultaneous-user limits and vendor licensing details may require a closer
  look at the electronic record or vendor platform.
- A record found through libraries beyond UC may be metadata only; it does not
  guarantee a lender.
- Availability is a search-time snapshot, not live shelf status.

## Human Testing

For stakeholder testing, use
[testing/human-testing-protocol.md](testing/human-testing-protocol.md). The
recommended first round is 3-5 local staff sessions. S01, S03, and S04 are the
best first scenarios because they test the ISBN report, an exploratory
catalog question, and the "what can you do?" introduction.

Participants should not paste API keys into chat. Their setup should be
completed before the test session.

## Layout

- [PRD.md](PRD.md) - product requirements and decisions.
- `skill/` - the skill itself: `SKILL.md`, `references/` (API dictionary,
  exploratory-mode guide, dormant PNX documentation, report specs), and
  `scripts/` (report implementation).
- `testing/` - round 1 test protocols, transcripts, scored reports, and run
  summary from the skill-testing-protocol.

## Usage

Invoke `$primo-ve-connector` with an ISBN list, an exploratory question, or a
report idea - or run the report script directly:

```bash
python skill/scripts/isbn_report.py isbns.txt -o report.csv --log run.jsonl
```

The script writes one CSV row per unique ISBN with title, found status, the
three zone columns, UCSD holding locations, a catalog permalink, and notes.
Duplicate input rows are collapsed into one row (with the original count
noted). Zone classification and the permalink pattern were verified live
against UCSD's instance on 2026-12-16; the 500-result pagination cap was
verified the same day.

For an exploratory local call-number pilot, you can also use the Mode B helper:

```bash
python skill/scripts/holdings_pilot.py --prefix PT1021 --max-holdings 100
```

This helper writes `holdings.csv`, `query-log.jsonl`, `status.json`, method
notes, and raw page responses. It is intentionally capped at 100 holdings by
default and explicitly reports that it is not a complete call-number sweep when
the prefix has more results.
