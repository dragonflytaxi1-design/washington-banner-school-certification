# PLAY content discovery and research playbooks

This project uses two complementary, read-only skills:

- [`$isdi-circle-community`](isdi-circle-community/SKILL.md) discovers anonymized community signals from the private ISDI Circle community.
- [`$special-olympics-elearn`](special-olympics-elearn/SKILL.md) inventories official Special Olympics learning and supporting resources.

Together they support PLAY content ideation for inclusive and adaptive sports without posting, interacting with members, enrolling in learning, changing course progress, or modifying either account.

## Routine 1: ISDI signal discovery

Use [the ISDI discovery playbook](isdi-circle-community/references/routine-discovery.md) for:

- a periodic scan of active spaces;
- a targeted topic or audience question;
- resource and event discovery;
- a gap check for under-discussed PLAY themes;
- a comparable update against a prior run.

Expected output: coverage, query log, anonymized signals, gaps, PLAY idea briefs, and carry-forward questions.

## Routine 2: Special Olympics learning research

Use [the eLearning research playbook](special-olympics-elearn/references/routine-research.md) for:

- a learning-catalog baseline or refresh;
- a course-family or audience inventory;
- a sport-specific resource scan;
- a current rules, standards, or training-requirement check;
- a comparison against a prior inventory.

Expected output: source coverage, learning inventory, changes, PLAY implications, verification needs, and carry-forward items.

## Routine 3: Cross-site synthesis

Use [the synthesis workflow](special-olympics-elearn/references/play-synthesis.md) after both source-specific runs are complete.

Sequence:

1. Collect and anonymize ISDI community signals.
2. Inventory applicable official Special Olympics learning.
3. Normalize both to shared PLAY themes.
4. Map signals to official learning anchors without forcing matches.
5. Separate evidence from interpretation.
6. Generate and rank original PLAY content opportunities.
7. Record verification needs and research gaps.

The core comparison is:

```text
Community signal → Official learning anchor → Relationship → PLAY opportunity
```

## Routine 4: Focused research sprint

For a narrow question, such as inclusive coaching, equipment access, youth participation, athlete leadership, or MATP:

1. Define one research question, intended audience, and date window.
2. Run a focused query set in ISDI.
3. Research the corresponding official learning family and newest supporting sources.
4. Produce a short synthesis matrix.
5. Return no more than five prioritized idea briefs unless the user requests a broader inventory.

## Evidence labels

Use these labels consistently:

- **Community evidence:** anonymized observation from ISDI.
- **Official guidance:** current Special Olympics source.
- **Inference:** interpretation connecting evidence.
- **Outside evidence needed:** claim requiring another authoritative source.
- **Access limitation:** content not verified because of authentication or visibility.

## Current project baseline

As of December 3, 2026:

- ISDI research is authenticated and private; public web indexing is insufficient.
- Special Olympics eLearning is a Docebo portal that may require authentication; official public resource pages are the fallback source layer.
- Both skills are strictly read-only.
- PLAY means the user's inclusive and adaptive sports content context; it is not expanded into an acronym without a supplied definition.
- Skills are validated without project virtual environments using a pinned dependency through `uv`.

## Validation

Validate both skills:

```bash
./validate-skills.sh
```

Validate one skill:

```bash
./validate-skills.sh isdi-circle-community
./validate-skills.sh special-olympics-elearn
```

The validation script uses `uv run --isolated --with PyYAML==6.0.3`, keeping dependency resolution in uv's central cache rather than creating a project `.venv`.

## Starter invocations

ISDI baseline:

```text
Use $isdi-circle-community to run a read-only baseline discovery scan for PLAY themes. Check active spaces and Posts, Comments, Lessons, and Events. Return the routine run record without names, quotations, screenshots, or private post text.
```

Special Olympics learning baseline:

```text
Use $special-olympics-elearn to build a read-only baseline inventory of learning relevant to inclusive coaching, Unified Sports, MATP, Young Athletes, fitness, safeguarding, and sport rules. Separate live-catalog access from public official sources.
```

Cross-site synthesis:

```text
Use the newest ISDI discovery record and Special Olympics learning record to run the PLAY synthesis workflow. Separate community evidence, official guidance, inference, and outside evidence needed. Return five prioritized content opportunities.
```

Focused sprint:

```text
Run a focused PLAY research sprint on [topic] for [audience]. Search ISDI read-only, map the strongest signals to current Special Olympics learning, and return a short synthesis matrix plus no more than five idea briefs.
```

## Run-record handling

Do not save a research run to disk unless the user asks. When persistence is requested, use an explicit destination and a sortable name such as:

```text
YYYY-MM-DD_isdi_[topic].md
YYYY-MM-DD_special-olympics_[topic].md
YYYY-MM-DD_play-synthesis_[topic].md
```

Keep raw private community material out of saved records. Store only coverage, query logs, anonymized paraphrases, source links, evidence labels, synthesis, and verification needs.
