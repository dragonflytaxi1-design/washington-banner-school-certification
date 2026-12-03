# Software and Data Development Lifecycle

This repository uses a lightweight SDLC for research data, Codex skills, playbooks, and Tableau-supporting assets. The process favors traceability and review over ceremony.

## Lifecycle

| Phase | Required output | Exit criteria |
| --- | --- | --- |
| 1. Plan | One scoped issue with the research question, affected artifact, evidence need, and acceptance criteria | Scope is small enough for one pull request; privacy and authorization limits are explicit |
| 2. Research | Source log with URL, organization, date checked, established fact, and uncertainty | Claims are reproducible; private ISDI material is anonymized and not copied into the repository |
| 3. Design | Proposed row, playbook, skill, or visualization change and its validation approach | Status vocabulary, schema impact, and downstream Tableau impact are understood |
| 4. Implement | A focused branch and minimal change set | No credentials, private member content, student data, posting actions, or unrelated changes are present |
| 5. Verify | Local validation results and manual evidence review | Repository checks and skill validation pass; CSV and links are reviewed in context |
| 6. Review | Pull request using the repository template | Evidence supports every factual change; uncertainty remains labeled; reviewer approves |
| 7. Release | Merge to `main`, release note when material, and refreshed visualization when applicable | `main` is green; published artifacts cite the matching commit or data date |
| 8. Operate | Backlog item or corrective issue for defects, drift, and workflow dependencies | Lessons are captured and prioritized for the next iteration |

## Change classes

- **Research data:** county, school, recognition, readiness, or evidence changes.
- **Skills and playbooks:** discovery, extraction, synthesis, and agent instructions.
- **Visualization:** Tableau workbook, embed, field mapping, status colors, and publication notes.
- **Workflow:** validation, CI, templates, dependency management, and repository governance.

Each pull request should use one primary change class. Split changes when evidence review and technical review would require different decisions.

## Branch and pull-request policy

Use short-lived branches named for their intent:

```text
data/<county-or-school>
skill/<skill-and-change>
viz/<visual-change>
workflow/<process-change>
fix/<defect>
```

Pull requests should:

1. Link the planning issue.
2. State what changed and why.
3. List sources and verification dates for factual changes.
4. Identify evidence labels and remaining uncertainty.
5. Report validation commands and results.
6. Explain any Tableau refresh or publication requirement.

Direct changes to `main` should be reserved for repository bootstrap or an urgent correction. Configure branch protection after the first successful push so pull requests and the `validate` check are required.

## Validation gates

Run before requesting review:

```bash
python3 scripts/validate_repository.py
./validate-skills.sh
git diff --check
```

The automated workflow repeats repository and skill validation on pull requests and pushes to `main`. Validation is intentionally read-only and uses no repository secrets.

Manual review remains required for:

- source authority and recency;
- school identity and county assignment;
- National Banner status and renewal interpretation;
- anonymization of private community signals;
- accessibility, labels, filters, and data freshness in Tableau;
- compliance with the prohibition on posting, commenting, outreach, enrollment, or account changes.

## Data and evidence controls

- Treat absence from one recognition list as inconclusive.
- Preserve uncertainty in the row or research record.
- Prefer official school, district, OSPI, government, Special Olympics, and first-party sources.
- Never store raw private community posts, names, quotations, screenshots, or unpublished contacts.
- Keep the Washington matrix at one row per county unless a schema change is approved.
- Treat Mercer Island High School in King County as the first 2027 target until a reviewed change says otherwise.

## Visualization release checklist

When the CSV changes materially:

1. Record the source and verification date for each changed row.
2. Run all validation gates.
3. Refresh the Tableau data source from the reviewed CSV.
4. Check county coverage, status counts, filters, tooltips, and the Mercer Island target.
5. Verify the public visualization and embed URL.
6. Record the repository commit and Tableau publication date in the pull request or release note.

## Security and dependency management

- Do not commit secrets or authentication state.
- Pin CI actions to immutable commit SHAs and annotate their release versions.
- Keep Python tooling isolated with `uv`; do not modify system Python.
- Record missing publishing or environment configuration in `BACKLOG.md`.
- Review dependency updates as workflow changes, including the validation evidence.

## Incident and correction path

For an inaccurate public claim or exposed private information:

1. Stop further publication or refresh work.
2. Open a narrowly scoped corrective issue without repeating sensitive content.
3. Correct the source data and any derived visualization.
4. Re-run validation and obtain review.
5. Document impact, correction date, and prevention action.

