# How to Add Something to the KE4CON Engineering Standard

*A printable, step-by-step guide · for KE4CON Engineering Standard 1.5.1 · Jim Rospopo, KE4CON*

> **In a nutshell.** Something new — a test procedure, an audit method, a rule, a kind of record — always
> goes through the same five steps: **(1) use it in the project first, (2) write down what it caught,
> (3) check that it helps more than one project, (4) promote it to the standard with a pull request, and
> (5) sync it into every project.** You do most of it by telling Claude what you want in plain words; the
> exact words to say are in the boxes below. Your job is to decide and to approve.

---

## What can be added

| You want to add… | Example | Where it ends up | Gets |
|---|---|---|---|
| **A new audit method** (a new way of hunting for bugs) | "Replay a real radio's recorded replies through the code and compare" | QA.md, the method catalog | the next **M-number** (M13, M14, …) |
| **A new test procedure** (a step every test session should do) | "Any command that is supposed to undo something gets tested on the real device" | QA.md (testing rules) or WORKFLOW.md (sessions) | a new bullet in the right section |
| **A new principle** (a standing rule for every decision) | "Never ship a feature the owner hasn't seen working" | PRINCIPLES.md, plus one line in ESSENTIALS.md | the next **P-number** (P17, P18, …) |
| **A new kind of record** (something new for the audit trail) | "A log of every firmware version each radio was tested on" | AUDIT-TRAIL.md, plus a ready-made template | a new numbered section and a file in `templates/` |
| **A change to an existing rule** | "Make the warning-free build rule cover the documentation scripts too" | wherever the rule lives | a version bump (see step 4) |

**Rule of thumb:** if it only applies to one radio, one program or one quirk, it stays in that project.
If it would have saved trouble in a *different* project too, it belongs in the standard.

---

## Step 1 · Use it in the project first

A new rule earns its place by catching something real. So it starts life inside the project where you
needed it.

**Say to Claude** (in a session for that project):

> "Add this as a rule for this project: *[describe the rule or test]*. Put it in CLAUDE.md (or the test
> checklist), and run it now."

**What happens:** Claude adds it to the project's own rules and uses it. If it is a test, it is run.

**You will see:** a pull request in that project with the new rule, and the results of running it.

---

## Step 2 · Write down what it caught

The evidence is what makes the rule worth keeping. Every project keeps a **findings ledger** —
`docs/internal/audit/FINDINGS.md` — and near the top it has a section called **"Candidates for the
standard"**.

**Say to Claude:**

> "Record what this found in the findings ledger, and list it under Candidates for the standard."

**What happens:** two entries are written:

- a **session entry** — the date, what was tested (and on which device and firmware), and what was found;
- a **candidate line** — what the rule is, the evidence, and why it might help other projects.

A candidate line looks like this:

> ☐ *Test every "undo" command on the real device* — evidence: 2026-11-29, the "resume" command did not
> release a hold on the real device — general because: any program that controls hardware has undo-type
> commands.

**You will see:** both entries in the same pull request as the work.

---

## Step 3 · Check it helps more than one project

Before promoting, answer these four questions. You can ask Claude to answer them with you:

> "Is the candidate *[name]* general enough for the engineering standard?"

1. **Would it have helped in a different project?** (IcomRigControl, SDS Studio, FieldCommand-IMS, …)
2. **Can it be written without naming one device or one program?** (Naming where it was *learned* is fine.)
3. **Did it catch something real**, or is it only a good idea so far? (Good ideas wait until they do.)
4. **Does it conflict with an existing rule?** If yes, it is a *change* to that rule (see "Changing or
   removing a rule" below).

If the answers are yes, yes, yes, no — promote it. Otherwise leave it in the project; nothing is lost.

---

## Step 4 · Promote it to the standard

This is done in the **Engineering-Standards** repository, as a pull request (PR) you review.

**Start a Claude Code session with the standards repository** (on the web at claude.ai/code, choose
`KE4CON/Engineering-Standards`; or in the Claude desktop app on your computer, open that folder). Then:

> "Promote the candidate *[name]* from *[project]* into the KE4CON Engineering Standard as a new
> *[audit method / test procedure / principle / kind of record]*. Here is the evidence: *[paste the
> candidate line, or say where it is]*."

**What Claude does** (and you can check every item in the pull request):

| ✔ | What should be in the pull request |
|---|---|
| ☐ | The rule written for **any** project: **what** it is, **why** (the incident), and **how** to do it. |
| ☐ | The right **number**: a new audit method is the next **M**-number; a new principle the next **P**-number. Old numbers are never changed. |
| ☐ | A one-line summary added to **ESSENTIALS.md** if it is something every session must remember. |
| ☐ | A **template** in `templates/` if it is a new kind of record. |
| ☐ | The **version** raised in `VERSION` (and the version lines in the documents) — see the table below. |
| ☐ | A **CHANGELOG.md** entry: the new version, the date, what was added, why, and **which project it came from**. |

**Which version number to raise**

| The change is… | Raise | Example |
|---|---|---|
| Wording, a typo, a clearer example | the **last** number (patch) | 1.1.0 → 1.1.**1** |
| A new rule, method, procedure or record | the **middle** number (minor) | 1.1.0 → 1.**2**.0 |
| A rule changed in meaning, relaxed or removed | the **first** number (major) | 1.2.0 → **2**.0.0 |

**Review and merge it on GitHub:**

1. Open the link Claude gives you (it looks like `https://github.com/KE4CON/Engineering-Standards/pull/2`).
2. Click the **Files changed** tab and read the new text. Check the list above.
3. If something is wrong, tell Claude in the same session (for example, *"say it more simply"*), and it
   updates the same pull request.
4. When you are happy, tell Claude **"merge it"** — or on the GitHub page click **Ready for review**, then
   **Merge pull request**, then **Confirm merge**.

**You will see:** the pull request turn purple with the word **Merged**. The standard now has the new
version.

---

## Step 5 · Sync it into every project

Each project keeps its own copy of the standard in its `standards/` folder. After a new version is
merged, every project's automatic check shows a yellow warning on GitHub: *"standards/ is version 1.1.0;
the latest is 1.2.0."* That is your reminder — nothing is broken.

**Say to Claude** (in a session for each project, when you next work on it):

> "Sync the KE4CON Engineering Standard to the latest version in this project."

**What happens:** Claude runs the sync script, which updates the `standards/` folder; reads the standard's
CHANGELOG to see what is new; applies the new rule going forward; and, in the **project where the rule
came from**, replaces the project's own copy of the rule with a pointer to the standard and marks the
candidate line ☑ with the version.

**You will see:** a small pull request titled like *"Standards: sync KE4CON Engineering Standard 1.2.0"*.

You do not have to sync every project the same day. Sync each one the next time you work on it.

---

## Changing or removing a rule

The same five steps, with two differences:

- **Say why.** The CHANGELOG entry must say what changed and **why** — the evidence that the old rule was
  wrong or too strict.
- **A major version** (2.0.0) if the meaning changed or the rule was relaxed or removed. After syncing a
  major version, each project re-checks itself against the changed rule:

> "Sync the standard to 2.0.0 and re-check this project against what changed."

Never just delete a rule in a project because it is inconvenient. If a rule truly cannot apply to one
project, record that as a **decision** in the project's CLAUDE.md, with the reason.

---

## Quick reference

**Where things live**

| What | Where |
|---|---|
| The standard (the official copy) | github.com/KE4CON/Engineering-Standards |
| One-page summary every project loads | `ESSENTIALS.md` |
| Audit methods M0–M12 (and new ones) | `QA.md` |
| Principles P1–P16 (and new ones) | `PRINCIPLES.md` |
| The kinds of records each project keeps | `AUDIT-TRAIL.md` |
| How projects adopt, sync and grow the standard | `ADOPTION.md` |
| History of the standard | `CHANGELOG.md` |
| A project's copy of the standard | `standards/` in that project |
| A project's findings and candidates | `docs/internal/audit/FINDINGS.md` in that project |
| A project's change diary | `docs/CHANGELOG.md` in that project |
| This guide | `guides/How_To_Add_To_The_Standard.pdf` (printable) and `.md` (the source) |

**Words to say to Claude**

| To… | Say |
|---|---|
| Try a new rule in a project | "Add this as a rule for this project: … and run it now." |
| Record what it found | "Record what this found in the findings ledger, and list it under Candidates for the standard." |
| Check it is general | "Is the candidate … general enough for the engineering standard?" |
| Promote it | "Promote the candidate … from … into the KE4CON Engineering Standard as a new …" |
| Merge the change | "Merge it." |
| Update a project | "Sync the KE4CON Engineering Standard to the latest version in this project." |
| See what's waiting | "What candidates for the standard are listed in this project's findings ledger?" |
| Run an audit by name | "Run audit method M5 (Concurrency and Resource Audit) on this project." |

---

## Troubleshooting

- **A project's GitHub page shows a yellow "Engineering standard" warning.** — A newer version of the
  standard exists. Nothing is broken. Ask Claude to sync the standard in that project (step 5).
- **The warning says the project has no `standards/` folder.** — That project has not adopted the standard
  yet. Ask: *"Adopt the KE4CON Engineering Standard in this project"* (ADOPTION.md has the steps).
- **Claude says it cannot reach the standards repository.** — Start the session from the standards
  repository itself (step 4), or tell Claude: *"Attach KE4CON/Engineering-Standards to this session."*
- **Two projects suggest the same rule.** — Promote it once and name both projects in the CHANGELOG.
- **You are not sure whether something is general.** — Leave it as a candidate. Candidates cost nothing,
  and a second project needing the same thing is the best proof.
- **You forgot which number comes next.** — Claude reads the current list and picks it; you only check it
  in the pull request. Numbers are never reused or changed.
- **A merged change turns out to be wrong.** — Do not undo it by hand. Ask for a new pull request that
  corrects it, with its own version bump and CHANGELOG entry saying why.

---

*Rebuild this PDF after editing the source: `python scripts/build_guides.py` (needs `pip install markdown
playwright`). The `.md` file is the source; never edit the PDF.*
