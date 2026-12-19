# KE4CON Engineering Standard (this repository) — Findings Ledger

Every audit and test session on this repository, newest first, and what happened to each finding.
(KE4CON Engineering Standard — QA.md and AUDIT-TRAIL.md, §2.)

Status: ☑ fixed (name the check or test) · ◐ partial · ☐ open · ⏸ won't-fix (give the reason).

## Audit hooks — fill in once, keep current

| Hook | This repository |
|---|---|
| **Languages / stack** | Markdown documents; Python 3 scripts (standard library, plus Playwright and `markdown` for PDFs) |
| **Build command** | `python scripts/build_github_guide.py` then `python scripts/build_guides.py` (PDFs) |
| **Test command** | `python scripts/check_standard.py` and `python scripts/build_github_guide.py --check` (CI runs both) |
| **Run / launch** | `python docs/build_reader.py`, then open `docs/reader/index.html` |
| **Real-world side effects** (P8) | `docs/screenshots/capture.py` opens public GitHub pages, signed out; nothing is written to GitHub |
| **Canonical spec / docs to check against** (M9) | docs.github.com for every GitHub menu name and price rule in the GitHub Guide |

---

## Candidates for the standard

- ☑ 1.5.3 — **The web reader template could not show acronym highlights.** `templates/build_reader.py` escapes HTML,
  so a highlighted first definition (DOCUMENTATION.md, "Audience & voice") shows only as bold on the web.
  Evidence: GitHub Guide, 2026-12-19. General because every project's reader has the same gap. Proposed:
  give the chapter JSON a highlight markup that both the reader and the Word build understand. Fixed in
  PR #18: `==…==`. Test: `build_github_guide.py --check` (fails on a missing or doubled highlight — tried);
  the web page shows 9 highlights in the GitHub Guide (checked in a browser).
- ☑ 1.5.2 — **`scripts/build_guides.py` used older navy and gold** (`#1F3864`, `#C9A227`), not Look B (`#1F3A5F`,
  `#D9A521`), for the printable guides here. Evidence: read the file, 2026-12-19. Fixed in PR #17. Test:
  `check_standard.py` `check_guide_colors` (fails when NAVY is set back to the old value — tried).
- ☐ **Pictures of websites:** take them signed out, in an empty browser profile, with the time zone set to
  UTC, and draw the circles from the page's own elements (not fixed positions), so a retake still circles
  the right spot and fails loudly when the site changes. Evidence: `docs/screenshots/capture.py`,
  2026-12-19. General because any guide about a website needs this.

---

## Sessions

### 2026-12-19 — GitHub Guide build (Claude, macOS; M9 check against docs.github.com)
Scope: the ten chapters, the web page, the PDF and the three AUTO pictures. Not covered: the seven
LIVE/PHOTO pictures (owner, signed in); the final PDF in Segoe UI on Windows (this PDF was made on macOS
with Chrome, so the font is substituted — fine for reading, per DOCUMENTATION.md).
- ☑ Acronym check: `build_github_guide.py --check` fails when a chapter uses "PR" before defining it
  (tested by adding "A PR" to chapter 1's first paragraph — it failed as expected — then restored).
- ☑ Web page tested in a browser at desktop and iPad (768 × 1024) size: 10 chapters, PDF download link, pictures shown.
- ☐ **Unverified GitHub wording** (docs.github.com does not quote it, or it was not checked on a signed-in
  page). The guide words these loosely; confirm when the LIVE pictures are taken:
  - the exact error text when an Actions job is not started because of a spending limit;
  - the billing menu's name in the Settings list (the guide gives the address github.com/settings/billing,
    which the docs do give);
  - the names of the Watch menu's choices and the notification settings' section names;
  - "This branch is out-of-date with the base branch" and "This branch has conflicts that must be resolved";
  - GitHub Desktop's "Current Repository" label (the docs give "Current Branch", "Fetch origin", "Pull origin").
- Verified from docs.github.com on 2026-12-19 (two sources: the docs and the live public pages where
  visible): standard runners free in public repositories; personal-account budgets at
  github.com/settings/billing → Budgets and alerts → New budget, with "Stop usage when budget limit is
  reached"; 2FA path (Settings → Access → Password and authentication); keyboard shortcuts ?, S or /,
  G P, G A, G C, T; GitHub Desktop "Fetch origin" / "Pull origin". The "about ten times" Mac-versus-Linux
  figure is worked out from GitHub's published per-minute prices (macOS 3-or-4-core versus Linux 2-core),
  not quoted from GitHub.
