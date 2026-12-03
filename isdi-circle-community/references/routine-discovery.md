# Routine ISDI content discovery

Use this playbook for a repeatable read-only scan of the private ISDI Circle community. It inherits every privacy and no-mutation rule from the skill entrypoint.

## Baseline

Baseline observed December 3, 2026:

- the community requires an authenticated Circle browser session;
- primary active research surfaces include Feed, Member Action Hub, Ask the Experts, Resource Library, Courses, and Events;
- the sidebar group **Not Currently Using** is excluded by default;
- Circle search can return relevant comments even when it returns zero posts;
- initial exact searches for `adaptive sports` and `inclusive sports` were sparse, so adjacent terms are important without implying a trend.

Re-check the live interface on every run. The baseline is orientation, not current-state evidence.

## Define the run

Record:

- run date and local timezone;
- research question or PLAY theme;
- requested date window, or `not available`;
- active spaces and result types included;
- exclusions and access limitations;
- whether this is a baseline, update, targeted sprint, or gap check.

If the user does not specify a topic, use a balanced query set covering participation, access, athlete agency, coaching practice, systems barriers, and belonging. Keep the set small enough to review deliberately.

## Execute

1. Confirm the browser is on `community.i4sdi.org` and already authenticated. Never expose automatic-login tokens.
2. Check active-space names against the live sidebar and note meaningful changes from the stored community map.
3. Run the chosen queries. For each query, inspect Posts, Comments, Lessons, and Events; skip Messages and Members.
4. Retain only results that add a distinct PLAY signal. Capture title, type, space, visible date, URL, anonymized paraphrase, and relevance.
5. Record zero-result queries and one adjacent-term broadening pass. Do not keep expanding until something appears.
6. Deduplicate overlapping results and group them into themes, questions, resources, events, or gaps.
7. Generate idea briefs only after the evidence table is complete.

## Stop conditions

Stop when any of these is true:

- new results repeat existing themes without adding evidence;
- the smallest useful set of relevant results has been reviewed;
- authentication or site access prevents further read-only research;
- the next action would open a prohibited surface or change account state.

## Run record

Use this structure:

```markdown
# ISDI discovery run — YYYY-MM-DD

## Scope
- Research question:
- Date window:
- Spaces checked:
- Result types checked:
- Access limitations:

## Query log
| Query | Posts | Comments | Lessons | Events | Notes |
|---|---:|---:|---:|---:|---|

## Signals
| Theme | Type | Space | Date | Anonymized signal | Source | Strength |
|---|---|---|---|---|---|---|

## Gaps and uncertainties
-

## PLAY idea briefs
1.

## Carry-forward
- Queries to repeat:
- Questions needing outside evidence:
- Live-site changes to verify next run:
```

Do not place member names, quotations, screenshots, profile URLs, or private post text in the run record.
