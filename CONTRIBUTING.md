# Contributing

Contributions should improve the accuracy, traceability, or repeatability of Washington Banner School research.

## Good contributions

- Confirm a school's county using an official school, district, OSPI, or government source.
- Confirm current National Banner recognition or renewal status using Special Olympics sources.
- Add a school-level readiness lead with a clear source and verification date.
- Improve a discovery or research playbook without adding posting or messaging actions.
- Correct ambiguous school names, especially the Washington `Lincoln High School` identity.

## Evidence requirements

Every factual change should include:

1. Source URL
2. Source organization
3. Date checked
4. What the source establishes
5. Any remaining uncertainty

Do not infer that a school is non-Banner merely because it is absent from a single recognition-year list.

## Pull-request guidance

- Start with one issue using the research or data change template.
- Use a short-lived `data/`, `skill/`, `viz/`, `workflow/`, or `fix/` branch.
- Keep one research question or data correction per pull request.
- Describe changed rows and the supporting evidence.
- Preserve uncertainty labels when evidence is incomplete.
- Do not add credentials, private student information, or unpublished school contacts.
- Do not add automated posting, commenting, or outreach behavior.
- Complete the pull-request template and report validation results.

See [`docs/SDLC.md`](docs/SDLC.md) for lifecycle gates and visualization release criteria.

## Local validation

Run before requesting review:

```bash
python3 scripts/validate_repository.py
./validate-skills.sh
git diff --check
```

## Agent contributions

Agents may perform read-only discovery, extraction, comparison, and synthesis. Agent-generated changes should identify the playbook used and retain source links so a human reviewer can reproduce the result.

