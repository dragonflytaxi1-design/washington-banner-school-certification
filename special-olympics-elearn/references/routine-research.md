# Routine Special Olympics learning research

Use this playbook for repeatable, read-only discovery across the Sports & Games eLearning portal and official supporting resources.

## Baseline

Baseline observed December 3, 2026:

- the Sports & Games portal is a Docebo application and presented a sign-in page when no authenticated session was available;
- public official Special Olympics pages provide course summaries, audiences, learning topics, languages, rules, coaching standards, and program context;
- relevant learning families include coach pathway modules, Unified Sports, Fitness through Sport, Young Athletes, MATP, safeguarding, Sport Rules Article 1, athlete registration and medical forms, webinars, and sport-specific education;
- catalog availability, translations, rules, certification notes, and international coaching standards are time-sensitive.

Re-check the live portal and current official pages on every run.

## Define the run

Record:

- run date and local timezone;
- research question, audience, sport, or PLAY theme;
- sources included;
- live-portal authentication state;
- whether the goal is a baseline inventory, update scan, targeted curriculum map, or standards check;
- prior run used for comparison, if any.

## Execute

1. Open the Sports & Games catalog. If already authenticated, inspect visible catalog metadata without enrolling or launching a course.
2. If logged out, record the portal as `login-required` and continue with the official public source hierarchy in `catalog-guide.md`.
3. Search by learning family, intended learner, sport, and relevant program term rather than relying on a single broad keyword.
4. Capture the standard catalog fields from `catalog-guide.md`, including access status and observation date.
5. Verify requirements, rules, certification, and coaching-standard claims on the newest applicable official page.
6. Deduplicate catalog and public-resource records that describe the same learning item.
7. Compare against the prior run and label each item `new`, `changed`, `unchanged`, `not found`, or `verification needed`. Absence from one surface does not prove withdrawal.

## Stop conditions

Stop when:

- the target learning families or research question have adequate official coverage;
- new sources repeat existing metadata;
- the next action would enroll, opt in, launch learning, alter progress, download a certificate, or expose learner data;
- a claim requires local-program, sport-governing-body, safety, legal, medical, or subject-matter confirmation.

## Run record

Use this structure:

```markdown
# Special Olympics learning research — YYYY-MM-DD

## Scope
- Research question:
- Audience/sport:
- Portal authentication state:
- Official sources checked:
- Comparison run:

## Learning inventory
| Learning item | Family | Audience | Purpose | Languages | Requirement status | Access | Updated/version | Source |
|---|---|---|---|---|---|---|---|---|

## Changes since prior run
| Item | Status | Evidence | Follow-up |
|---|---|---|---|

## PLAY implications
-

## Verification needs
-

## Carry-forward
- Items to re-check:
- Version-sensitive claims:
- Catalog access limitations:
```

Do not record credentials, personal learning history, enrollment, scores, assessment content, or certificates.
