# KE4CON Engineering Standard — rules for maintaining this repository

This repository IS the standard: the single source of truth for how every KE4CON project is engineered,
tested, recorded and documented. It contains no project code.

## Rules
- **The standard applies to itself.** PRINCIPLES.md, AUDIT-TRAIL.md and WORKFLOW.md govern work here too.
- **Change only by pull request**, one topic per PR, with:
  - a version bump in `VERSION` and in the "Version" line of README.md and each document's subtitle
    (patch = wording; minor = new rule or method; major = a rule changed or removed);
  - a CHANGELOG.md entry: version, date, what changed, **why**, and the PR number.
- **General rules only — no project's details inside a rule.** A rule, its reason and its examples are
  written so they apply to any project: no project names, device models, product-specific commands, file
  names or package names that only one project uses. Keep the *reason* (the incident, described in general
  terms, with its date). WHICH project a lesson came from is recorded only in CHANGELOG.md. The project
  register (ADOPTION.md) and the history in README.md naturally name projects; that is fine. So does
  naming a project as the **model or benchmark to copy** (DOCUMENTATION.md's "the APRS-Command User Manual
  is the benchmark", DISTRIBUTION.md's model workflow) — that points to an example, it does not carry the
  project's details into the rule. `scripts/check_standard.py` enforces this with an allow-list.
- **Every rule says what, why and how.** A rule without its reason gets re-debated; keep the reason.
- **Never weaken a rule silently.** Removing or relaxing one is a major version with the reason recorded.
- **Plain language.** Follow DOCUMENTATION.md's voice: short sentences, define acronyms on first use,
  American spelling.
- **Templates and the sync script stay in step** with the documents they reference.
- **Keep the project register in ADOPTION.md current** whenever a project adopts or re-syncs.
- After editing, check each changed file's size and both its ends (PRINCIPLES.md, P11).

## Layout
- `README.md` — overview, versioning, how the standard reaches projects.
- `ESSENTIALS.md` — the one-page summary projects import. **Keep it in step** with every rule change.
- `PRINCIPLES.md`, `QA.md`, `AUDIT-TRAIL.md`, `WORKFLOW.md`, `DOCUMENTATION.md`, `DISTRIBUTION.md`,
  `STACK-DOTNET.md`, `ADOPTION.md` — the standard.
- `VERSION` — the current version, one line (read by projects' CI check).
- `templates/` — drop-in files for adopting projects and for the user-level Claude file.
- `scripts/sync_standard.py` — copies the standard into a project's `standards/` folder.
- `scripts/check_standard.py` — the self-check (versions, ESSENTIALS covers every principle, links,
  neutrality). CI runs it (`.github/workflows/check.yml`); run it before every PR.
- **Never put signing account names, endpoints, profiles or local paths here** — this repository is
  public. Those go in the private section of each computer's user-level Claude file.
- `guides/*.md` → `guides/*.pdf` — printable how-to guides for Jim. The `.md` is the source; rebuild the
  PDF with `python scripts/build_guides.py` in the same PR as any change, and commit both. Keep each guide
  in step with the documents it describes (e.g. ADOPTION.md "How the standard grows").
- `docs/github-guide/chapters/*.json` — the source of the GitHub Guide. `python scripts/build_github_guide.py`
  writes `guides/GitHub_Guide.md` (never edit that file by hand; `--check` is the CI drift guard), then
  `python scripts/build_guides.py GitHub_Guide` makes the PDF. The same JSON is the web page:
  `docs/build_reader.py` + `.github/workflows/pages.yml` (copies of the templates — keep them identical),
  published at https://ke4con.github.io/Engineering-Standards/. Pictures: `docs/internal/screenshots/shotlist.json`;
  `python docs/screenshots/capture.py` retakes the AUTO ones (public pages, signed out — never billing,
  private repositories or personal details).
- `docs/internal/audit/FINDINGS.md` — this repository's findings ledger.
- `CHANGELOG.md` — history of the standard.
