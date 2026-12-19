# Emergency operations design doctrine

*KE4CON Engineering Standard 1.5.2 · Claude Code and Codex*

## P17 · Design for emergency operations under stress

**Why.** On December 19, 2026, the owner described real activations where time pressure leaves
little room to remember technical settings. A trained volunteer may be returning after months away.

**What.** Make familiar tasks repeatable by muscle memory. Guide unfamiliar tasks one step at a time.
On Windows, macOS and Linux, operators must be able to set up, use and recover the system without
commands, scripts, programming, editing files or knowing operating system internals.

**How.**
- Keep names, control positions, shortcuts and action order consistent across platforms, projects,
  training and live operations. Clearly label training mode and prevent unintended live actions.
- Offer safe defaults, device detection and reusable site profiles. Show what was selected.
  Allow correction, Back and Cancel without losing work. Keep advanced controls out of routine paths.
- Explain failures in plain language. Show what still works and one clear next step. Preserve work
  across interruptions. Keep essential local tasks usable offline. Identify unavailable services.
- Retain P8 and P9 safeguards. Never silently transmit, overwrite records or bypass authentication.
- Claude and Codex use this same rule. Before handoff, record the operator steps, test evidence
  and remaining gaps in the shared project record so the next assistant can continue.

**Acceptance check.** Have a representative operator start a task, repeat it from a saved profile
and recover from a missing device or network without a manual or terminal. Check each supported
platform. Record time, errors, prompts and help needed. Treat untested scenarios as unverified.
