#!/usr/bin/env python3
"""
Self-check for the KE4CON Engineering Standard repository (run in CI and before every PR):

  python scripts/check_standard.py

1. VERSION matches every version stamp (README "Version" line, each document's subtitle, ESSENTIALS,
   the printable guides).
2. Every principle in PRINCIPLES.md (P1, P2, …) has its one-line summary in ESSENTIALS.md.
3. Every relative Markdown link resolves to a file (and an #anchor to a heading, when given).
4. sync_standard.py copies every document of the standard to projects.
5. Rule documents name no project or device (CLAUDE.md, "General rules only"). Naming a project as the
   model or benchmark to copy is allowed only for the projects in BENCHMARKS.
6. The printable-guide builder (scripts/build_guides.py) uses Look B's navy and gold.
Exits 1 and lists every problem when anything fails.
"""
import os
import re
import sys

sys.dont_write_bytecode = True   # importing sync_standard.py must not leave a __pycache__ folder behind

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
RULE_DOCS = ["ESSENTIALS.md", "PRINCIPLES.md", "QA.md", "AUDIT-TRAIL.md", "WORKFLOW.md",
             "DOCUMENTATION.md", "DISTRIBUTION.md", "STACK-DOTNET.md"]
STAMPED = RULE_DOCS + ["ADOPTION.md"]
# Project and device names that must not appear inside a rule (provenance belongs in CHANGELOG.md).
FORBIDDEN = [r"IcomRig\s*Control", r"Sds\s*Studio", r"SDS\s*Studio", r"SDS\s*1[05]0", r"SDS\s*200",
             r"IC-7\d\d", r"Kestrel", r"FieldCommand", r"WoodstockWx", r"Uniden", r"Icom\b"]
# Projects a rule document may name as the model or benchmark to copy (nothing else about them).
BENCHMARKS = ["APRS-Command", "OpenTrack", "ActivationPlanner"]

problems = []


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return f.read()


def check_versions():
    v = read("VERSION").strip()
    if not re.fullmatch(r"\d+\.\d+\.\d+", v):
        problems.append(f"VERSION is not x.y.z: {v!r}")
        return
    if f"**Version {v}**" not in read("README.md"):
        problems.append(f"README.md: 'Version' line is not {v}")
    for rel in STAMPED:
        line = read(rel).splitlines()[2] if len(read(rel).splitlines()) > 2 else ""
        if f"v{v}" not in line and f"Version {v}" not in line:
            problems.append(f"{rel}: subtitle (line 3) does not say v{v}: {line[:80]!r}")
    gdir = os.path.join(ROOT, "guides")
    for name in sorted(os.listdir(gdir)) if os.path.isdir(gdir) else []:
        if name.endswith(".md") and f"Standard {v}" not in read(f"guides/{name}").splitlines()[2]:
            problems.append(f"guides/{name}: subtitle does not say Standard {v}")
    if f"## {v} " not in read("CHANGELOG.md"):
        problems.append(f"CHANGELOG.md has no '## {v} — <date>' entry")


def check_principles():
    nums = re.findall(r"^## P(\d+) ·", read("PRINCIPLES.md"), re.M)
    ess = read("ESSENTIALS.md")
    if [int(n) for n in nums] != list(range(1, len(nums) + 1)):
        problems.append(f"PRINCIPLES.md: principle numbers are not 1..n in order: {nums}")
    for n in nums:
        if f"**P{n} " not in ess:
            problems.append(f"ESSENTIALS.md: no summary line for P{n}")


def slug(heading):
    h = re.sub(r"[`*_]", "", heading.strip().lower())
    h = re.sub(r"[^\w\- ]", "", h)
    return h.replace(" ", "-")


def check_links():
    for dirpath, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for name in files:
            if not name.endswith(".md"):
                continue
            path = os.path.join(dirpath, name)
            rel = os.path.relpath(path, ROOT)
            text = open(path, encoding="utf-8").read()
            text = re.sub(r"```.*?```", "", text, flags=re.S)
            for target in re.findall(r"\]\(([^)\s]+)\)", text):
                if re.match(r"[a-z]+:", target):
                    continue
                file_part, _, anchor = target.partition("#")
                dest = os.path.normpath(os.path.join(dirpath, file_part)) if file_part else path
                if not os.path.exists(dest):
                    problems.append(f"{rel}: broken link -> {target}")
                elif anchor and dest.endswith(".md"):
                    heads = re.findall(r"^#+\s+(.*)$", open(dest, encoding="utf-8").read(), re.M)
                    if anchor not in {slug(h) for h in heads}:
                        problems.append(f"{rel}: link anchor not found -> {target}")


def check_neutral():
    rx = re.compile("|".join(FORBIDDEN))
    files = RULE_DOCS + [f"templates/{n}" for n in sorted(os.listdir(os.path.join(ROOT, "templates")))
                         if os.path.isfile(os.path.join(ROOT, "templates", n))]
    for rel in files:
        for i, line in enumerate(read(rel).splitlines(), 1):
            m = rx.search(line)
            if m:
                problems.append(f"{rel}:{i}: project/device name inside a rule: {m.group(0)!r} "
                                f"(provenance goes in CHANGELOG.md)")


def check_sync_list():
    """Every document of the standard must reach projects: sync_standard.py's lists must name it."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("sync", os.path.join(ROOT, "scripts", "sync_standard.py"))
    sync = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sync)
    shipped = set(sync.DOCS) | set(sync.DOTNET)
    for name in sorted(os.listdir(ROOT)):
        if name.endswith(".md") and name not in ("README.md", "CLAUDE.md", "AGENTS.md") and name not in shipped:
            problems.append(f"scripts/sync_standard.py does not copy {name} to projects")


def check_guide_colors():
    """The printable-guide builder uses the Look B colors from DOCUMENTATION.md's table (regression: it
    used older navy and gold until 1.5.2)."""
    doc = read("DOCUMENTATION.md")
    m = re.search(r"Navy / deep navy / gold \| `(#[0-9A-Fa-f]{6})` / `#[0-9A-Fa-f]{6}` / `(#[0-9A-Fa-f]{6})`", doc)
    if not m:
        problems.append("DOCUMENTATION.md: Look B table has no 'Navy / deep navy / gold' row")
        return
    src = read("scripts/build_guides.py")
    for name, value in (("NAVY", m.group(1)), ("GOLD", m.group(2))):
        if f'{name} = "{value}"' not in src:
            problems.append(f"scripts/build_guides.py: {name} is not the Look B value {value}")


def main():
    check_sync_list()
    check_guide_colors()
    check_versions()
    check_principles()
    check_links()
    check_neutral()
    if problems:
        print("Standard self-check FAILED:\n  " + "\n  ".join(problems))
        sys.exit(1)
    print(f"Standard self-check passed (version {read('VERSION').strip()}). "
          f"Benchmark projects allowed in rules: {', '.join(BENCHMARKS)}.")


if __name__ == "__main__":
    main()
