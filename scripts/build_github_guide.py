#!/usr/bin/env python3
"""
Build the GitHub Guide's printable Markdown from its single source of truth.

    python scripts/build_github_guide.py           # docs/github-guide/chapters/*.json -> guides/GitHub_Guide.md
    python scripts/build_github_guide.py --check   # CI drift guard: fail if the .md is stale or an acronym rule is broken
    python scripts/build_guides.py GitHub_Guide    # then the PDF (guides/GitHub_Guide.pdf)

The chapter JSON is the source (DOCUMENTATION.md, "House doc pipeline"). The same JSON feeds the web page
(docs/build_reader.py, published by .github/workflows/pages.yml), so the web page, the .md and the PDF can
never say different things. Never edit guides/GitHub_Guide.md by hand: edit the JSON and run this script.

Acronyms (DOCUMENTATION.md, "Audience & voice"): each chapter defines every acronym it uses, in bold, the
first time it appears — written **expansion (ACR)** — and that first definition is highlighted in the .md
and PDF. --check fails when a chapter uses an acronym before (or without) defining it.
Pure Python standard library.
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SRC = os.path.join(ROOT, "docs", "github-guide", "chapters")
OUT = os.path.join(ROOT, "guides", "GitHub_Guide.md")
SHOTS_FROM_MD = "../docs/github-guide/"          # image paths in the JSON are relative to the guide folder
ACRONYMS = ["PR", "2FA", "PDF", "URL", "CI"]     # every acronym this guide may use
PARTS = {1: "Part 1 · The basics", 2: "Part 2 · Setting up and the everyday routine",
         3: "Part 3 · Safety and money", 4: "Part 4 · Help and reference"}
TITLE = "Using GitHub — a Plain-English Guide"

problems = []


def load():
    chapters = []
    for path in sorted(glob.glob(os.path.join(SRC, "*.json"))):
        raw = json.load(open(path, encoding="utf-8"))
        chapters.append((int(raw["order"]), os.path.basename(path), raw["chapter"]))
    chapters.sort()
    return chapters


def block_texts(blocks):
    """Every piece of reader-visible text, in page order."""
    for b in blocks:
        for key in ("h1", "h2", "p"):
            if key in b:
                yield b[key]
        for key in ("bullets", "steps"):
            for t in b.get(key, []):
                yield t
        if "callout" in b:
            yield b["callout"].get("label", "")
            yield b["callout"].get("text", "")
        if "image" in b:
            yield b["image"].get("caption", "")
        if "table" in b:
            yield from b["table"].get("headers", [])
            for row in b["table"].get("rows", []):
                yield from row


def check_acronyms(name, ch):
    text = "\n".join([ch.get("title", ""), ch.get("subtitle", "")] + list(block_texts(ch.get("blocks", []))))
    for acr in ACRONYMS:
        first = re.search(rf"(?<![\w-]){re.escape(acr)}(?![\w-])", text)
        if not first:
            continue
        definition = re.search(rf"\*\*[^*]+? \({re.escape(acr)}\)\*\*", text)
        if not definition or not (definition.start() <= first.start() < definition.end()):
            problems.append(f"{name}: '{acr}' is used before it is defined as **expansion ({acr})** in this chapter")


def highlight_first(text, defined):
    """Wrap the chapter's FIRST bold definition of each acronym in <mark class="acro">."""
    def repl(m):
        acr = m.group(2)
        if acr in ACRONYMS and acr not in defined:
            defined.add(acr)
            return f'<mark class="acro">**{m.group(1)} ({acr})**</mark>'
        return m.group(0)
    return re.sub(r"\*\*([^*]+?) \(([A-Z0-9]+)\)\*\*", repl, text)


def render(chapters, version):
    md = [f"# {TITLE}", "",
          f"*A printable, step-by-step guide · for KE4CON Engineering Standard {version} · Jim Rospopo, KE4CON*", "",
          "<!-- GENERATED from docs/github-guide/chapters/*.json by scripts/build_github_guide.py — do not edit by hand. -->", "",
          "> **Read it on the web.** The same guide, always current, with search, is on this standard's web page "
          "at <https://ke4con.github.io/Engineering-Standards/>. On an iPad: open it in Safari, tap **Share**, then "
          "**Add to Home Screen**.", "",
          "## Contents", ""]
    part = None
    for n, (order, _, ch) in enumerate(chapters, 1):
        if order // 100 != part:
            part = order // 100
            md += ["", f"**{PARTS.get(part, f'Part {part}')}**", ""]
        md.append(f"{n}. {ch['title']}")
    md.append("")
    for n, (order, name, ch) in enumerate(chapters, 1):
        defined = set()
        md += ['<div style="page-break-before: always"></div>', "", f"## {n}. {ch['title']}", ""]
        if ch.get("subtitle"):
            md += [f"*{ch['subtitle']}*", ""]
        for b in ch.get("blocks", []):
            hl = lambda t: highlight_first(t, defined)
            if "h1" in b:
                md += [f"### {b['h1']}", ""]
            elif "h2" in b:
                md += [f"#### {b['h2']}", ""]
            elif "p" in b:
                md += [hl(b["p"]), ""]
            elif "bullets" in b:
                md += [f"- {hl(t)}" for t in b["bullets"]] + [""]
            elif "steps" in b:
                md += [f"{i}. {hl(t)}" for i, t in enumerate(b["steps"], 1)] + [""]
            elif "callout" in b:
                c = b["callout"]
                md += [f"> **{c.get('label', 'Note')}.** {hl(c['text'])}", ""]
            elif "image" in b:
                img = b["image"]
                rel = os.path.normpath(os.path.join("docs", "github-guide", img["path"])).replace(os.sep, "/")
                if os.path.isfile(os.path.join(ROOT, rel)):
                    md += [f"![{img['caption']}](../{rel})", "", f"*{img['caption']}*", ""]
                else:
                    md += [f'<div class="shot-missing">Picture to come ({os.path.basename(rel)}, see the shot list): '
                           f"{img['caption']}</div>", ""]
            elif "table" in b:
                t = b["table"]
                md += ["| " + " | ".join(t["headers"]) + " |", "|" + "---|" * len(t["headers"])]
                md += ["| " + " | ".join(hl(c) for c in row) + " |" for row in t["rows"]] + [""]
            elif "code" in b:
                code = b["code"] if isinstance(b["code"], str) else "\n".join(b["code"])
                md += ["```", code, "```", ""]
    return "\n".join(md).rstrip() + "\n"


def main():
    version = open(os.path.join(ROOT, "VERSION"), encoding="utf-8").read().strip()
    chapters = load()
    if not chapters:
        problems.append(f"no chapters in {SRC}")
    for _, name, ch in chapters:
        check_acronyms(name, ch)
    text = render(chapters, version)
    if "--check" in sys.argv:
        current = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else ""
        if current != text:
            problems.append("guides/GitHub_Guide.md is out of date: run python scripts/build_github_guide.py "
                            "and commit the result (and rebuild the PDF)")
    if problems:
        print("GitHub Guide check FAILED:\n  " + "\n  ".join(problems))
        return 1
    if "--check" in sys.argv:
        print(f"GitHub Guide check passed ({len(chapters)} chapters, .md current).")
        return 0
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote guides/GitHub_Guide.md ({len(chapters)} chapters). Now: python scripts/build_guides.py GitHub_Guide")
    return 0


if __name__ == "__main__":
    sys.exit(main())
