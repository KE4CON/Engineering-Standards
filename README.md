# KE4CON Engineering Standard

**Version 1.5.3** · Owner: Jim Rospopo, KE4CON · Applies to every KE4CON project — past, present and future.

One set of engineering and design principles, one quality assurance (QA) process, one audit trail and one
development workflow, kept in one place so every project works the same way. Each project adopts this
standard and adds only what is unique to it.

> **In a nutshell.** Order the work so nothing finished has to be redone. Never guess — ground every value
> in the real source, verify it a second way, and write down what is not yet confirmed. Protect the user's data above all.
> Every bug gets a test before you move on. Keep a written record of what changed, what was found, and
> what was decided — and why.

> **Printable how-to:** [guides/How_To_Add_To_The_Standard.pdf](guides/How_To_Add_To_The_Standard.pdf) —
> the step-by-step procedure (with the exact words to say to Claude) for adding a new test procedure,
> audit method, principle or kind of record to this standard, and rolling it out to every project.

> **Using GitHub — a Plain-English Guide:** read it on the web at
> <https://ke4con.github.io/Engineering-Standards/> (works on an iPad, even offline once opened), or print
> [guides/GitHub_Guide.pdf](guides/GitHub_Guide.pdf). Every busy GitHub page with only the spots that matter
> circled, the everyday routine with Claude, and what to do when something goes wrong.

## The documents

| Document | What it covers |
|---|---|
| [ESSENTIALS.md](ESSENTIALS.md) | **The one-page summary** every project imports into CLAUDE.md, so it is in mind in every session. |
| [PRINCIPLES.md](PRINCIPLES.md) | **Engineering and design principles** — the standing rules every decision follows. |
| [QA.md](QA.md) | **Quality assurance process** — the gates, the 12 audit methods, and how to keep tests reliable. |
| [AUDIT-TRAIL.md](AUDIT-TRAIL.md) | **Audit trail** — the changelog, findings ledger, verified/unverified lists and decision records every project keeps. |
| [WORKFLOW.md](WORKFLOW.md) | **Development workflow** — session start, branches and pull requests, CI, releases, the docs pipeline. |
| [DOCUMENTATION.md](DOCUMENTATION.md) | **Documentation and installer standards** — audience, voice, the three core guides, the house pipeline. |
| [DISTRIBUTION.md](DISTRIBUTION.md) | **Code signing and distribution** — how every app is built, signed and shipped (no secrets — names and patterns only). |
| [STACK-DOTNET.md](STACK-DOTNET.md) | **C# / .NET / Avalonia rules** — the stack-specific lessons (applies to .NET projects only). |
| [ADOPTION.md](ADOPTION.md) | **How a project adopts the standard**, and the register of every KE4CON project and its status. |
| [guides/](guides/) | **Printable step-by-step guides** (PDF, built from the `.md` beside it with `scripts/build_guides.py`). The GitHub Guide's `.md` is itself generated from `docs/github-guide/chapters/*.json` by `scripts/build_github_guide.py`, and the same chapters are the web page. |
| [templates/](templates/) | Drop-in files: the CLAUDE.md section, changelog, findings ledger, CI check, `.gitattributes`, the `docs/build_all.py` rebuild-and-drift-guard script, the web manuals reader (`build_reader.py` + `pages.yml`), the guide PDF maker (`make_pdf.py` + `word_pdf.ps1`), and the user-level Claude file for your own computers. |
| [CHANGELOG.md](CHANGELOG.md) | Every change to this standard, newest first. |

## How it reaches every project

1. **In each repository.** `scripts/sync_standard.py` copies the standard into that project's
   `standards/` folder, stamped with the version. The project's `CLAUDE.md` imports the one-page
   `ESSENTIALS.md`, so every Claude Code session in that project — on your computer or in the cloud — works
   by it; the full documents sit beside it and are read when a task needs them (importing them all would
   load ~900 lines into every session). The project's own
   `CLAUDE.md` then holds only what is unique to that project.
2. **On your own computers.** `templates/user-CLAUDE.md` goes in Claude Code's user-level file
   (`~/.claude/CLAUDE.md` on macOS/Linux, `%USERPROFILE%\.claude\CLAUDE.md` on Windows), so even a brand-new
   project starts under the standard from its first session. One setup script per computer
   (`scripts/setup-computer.ps1` for Windows, `scripts/setup-computer.sh` for macOS/Linux) puts it there,
   and adds a start-up hook so every Claude Code session first fetches the newest standard — whichever
   computer you sit down at (WORKFLOW.md, "Keeping every computer on the current standard").
3. **Staying current.** A small CI job in each project (`templates/standard-check.yml`) compares the
   project's copy with the latest version here and posts a warning — never a failure — when it falls behind.

## Changing the standard

The standard changes only on purpose: by pull request to this repository, with a version bump and a
[CHANGELOG.md](CHANGELOG.md) entry saying what changed and why. See [CLAUDE.md](CLAUDE.md) for the rules.

**It is meant to grow.** When a project needs a new test procedure or audit method, or learns a new rule
the hard way, the project uses it first, records the evidence in its findings ledger under "Candidates for
the standard", and then promotes it here so every project gets it — see
[ADOPTION.md](ADOPTION.md#how-the-standard-grows-from-a-projects-lesson-to-everyones-rule).

- **Patch** (1.0.**x**) — wording, typos, clarifications. No project needs to act.
- **Minor** (1.**x**.0) — a new rule or method. Projects pick it up on their next sync.
- **Major** (**x**.0.0) — a rule changes or is removed. Each project re-checks its adoption.

## Where it came from

Version 1.0 is distilled from two projects: **IcomRigControl** (where most of these rules were learned,
often the hard way, August–December 2026) and **SDS Studio** (which adopted them and added the
hardware-verification discipline). Rules cite the project and date they came from, so the reason
behind each one is never lost (in [CHANGELOG.md](CHANGELOG.md), not inside the rules).

Version 1.1 folds in the owner's own standing rules from his user-level Claude file (August–December
2026): the real "Rule #1" on order of work (learned on a multi-board hardware project), two-tool
verification and PDF table grounding, single source of truth, project status currency, documentation
highlighting and chapter grouping, and code signing.

Version 1.2 folds in the rules from the owner's Mac (cross-platform tools), settles the house visual
style ("Look B", measured from the current APRS-Command manuals) and adds the per-computer setup script.

Copyright © 2026 James Rospopo, KE4CON.
