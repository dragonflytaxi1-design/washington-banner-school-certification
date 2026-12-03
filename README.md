# Washington Inclusive Sports Banner School Tracker

An open research and coordination project for tracking Special Olympics Unified Champion School® National Banner readiness across Washington State.

The project begins with **Mercer Island High School in King County** as the first 2027 recognition target. It is designed to support evidence gathering, county-level coverage analysis, repeatable research playbooks, and future agent-assisted contributions.

## Current visualization

[Explore the Washington Banner School County Status visualization on Tableau Public](https://public.tableau.com/views/WashingtonBannerSchoolCountyStatus/WashingtonBannerSchoolCountyStatus?:showVizHome=no).

[![Washington Banner School County Status](https://public.tableau.com/static/images/Wa/WashingtonBannerSchoolCountyStatus/WashingtonBannerSchoolCountyStatus/1_rss.png)](https://public.tableau.com/views/WashingtonBannerSchoolCountyStatus/WashingtonBannerSchoolCountyStatus?:showVizHome=no)

The current matrix represents all 39 Washington counties using four working statuses:

- `2027 priority target`
- `Verified 2026 Banner`
- `Other Banner evidence—verify`
- `Inventory pending`

## Repository contents

- [`washington_banner_school_county_matrix.csv`](washington_banner_school_county_matrix.csv) — county research matrix and action queue
- [`tableau/README.md`](tableau/README.md) — Tableau visualization notes
- [`tableau/embed.html`](tableau/embed.html) — interactive embed suitable for GitHub Pages
- [`isdi-circle-community/`](isdi-circle-community/) — read-only ISDI community discovery skill
- [`special-olympics-elearn/`](special-olympics-elearn/) — Special Olympics learning-resource research skill
- [`PLAYBOOKS.md`](PLAYBOOKS.md) — repeatable discovery and synthesis workflows
- [`BACKLOG.md`](BACKLOG.md) — project dependencies and workflow improvements
- [`docs/SDLC.md`](docs/SDLC.md) — planning, evidence, implementation, validation, review, and release workflow

## Research guardrails

- This project does not post to community sites or act on behalf of schools.
- Public sources are used for read-only research and evidence gathering.
- Absence from the latest recognition class is not treated as proof that a school is not an active Banner school.
- Ambiguous school identities and renewal status remain explicitly marked for verification.
- National Banner recognition is awarded school-by-school, even when a district coordinates the work.

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md) before proposing corrections, new school evidence, or automation changes.

All changes follow the [repository SDLC](docs/SDLC.md). Validate a proposed change with:

```bash
python3 scripts/validate_repository.py
./validate-skills.sh
git diff --check
```

## License

No license has been selected yet. Until one is added, normal copyright restrictions apply.

