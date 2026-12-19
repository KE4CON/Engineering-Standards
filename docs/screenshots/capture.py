#!/usr/bin/env python3
"""
Retake every AUTO picture of the GitHub Guide (DOCUMENTATION.md, "Screenshots").

    python docs/screenshots/capture.py            # every AUTO row of the shot list
    python docs/screenshots/capture.py pr-page    # one picture (file name with or without .png)

Each AUTO picture is a PUBLIC page of this repository, opened SIGNED OUT in a brand-new, empty browser
profile (no cookies, no history, no sign-in), so it can never show the owner's account, private
repositories, email or billing. The time zone is set to UTC so no location shows. The spots the guide
talks about are circled and numbered on the page itself before the picture is taken; the shot list
(docs/internal/screenshots/shotlist.json) says which, and where each picture goes. LIVE and PHOTO rows
are listed for the owner and never captured here.

Needs:  pip install playwright   (uses the installed Google Chrome or Microsoft Edge; no download).
CHECKLIST_BROWSER=msedge|chrome|chromium chooses the browser (default: Edge on Windows, Chrome elsewhere).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.abspath(os.path.join(HERE, ".."))
SHOTS = os.path.join(DOCS, "internal", "screenshots")
RING = "#D9534F"      # Look B "Warning" border — the circle
BADGE = "#1F3A5F"     # Look B navy — the number

DRAW = """
(marks) => {
  marks.forEach((m, i) => {
    const r = document.createElement('div');
    Object.assign(r.style, {position:'fixed', left:(m.x-m.pad)+'px', top:(m.y-m.pad)+'px',
      width:(m.w+2*m.pad)+'px', height:(m.h+2*m.pad)+'px', border:'4px solid %RING%',
      borderRadius:'999px', zIndex:2147483646, pointerEvents:'none', boxSizing:'border-box'});
    const b = document.createElement('div');
    b.textContent = String(i + 1);
    const bx = m.right ? (m.x + m.w + m.pad - 14) : (m.x - m.pad - 16);
    Object.assign(b.style, {position:'fixed', left:bx+'px', top:(m.y-m.pad-16)+'px',
      width:'30px', height:'30px', borderRadius:'50%', background:'%BADGE%', color:'#fff',
      font:'bold 17px/30px Arial, sans-serif', textAlign:'center', zIndex:2147483647,
      border:'2px solid #fff', pointerEvents:'none'});
    document.body.appendChild(r); document.body.appendChild(b);
  });
}
""".replace("%RING%", RING).replace("%BADGE%", BADGE)


def browser_channel():
    choice = os.environ.get("CHECKLIST_BROWSER", "").strip().lower()
    if choice:
        return None if choice == "chromium" else choice
    return "msedge" if sys.platform == "win32" else "chrome"


def find(page, mark):
    """The first VISIBLE element for a mark (css list tried in order, or visible text)."""
    if "text" in mark:
        loc = page.get_by_text(mark["text"])
        for i in range(loc.count()):
            if loc.nth(i).is_visible():
                return loc.nth(i)
        return None
    for css in [c.strip() for c in mark["css"].split(",")]:
        loc = page.locator(css)
        for i in range(min(loc.count(), 20)):
            if loc.nth(i).is_visible():
                return loc.nth(i)
    return None


def capture(page, shot):
    page.goto(shot["url"], wait_until="networkidle")
    marks = []
    for n, mark in enumerate(shot.get("marks", []), 1):
        el = find(page, mark)
        box = el.bounding_box() if el else None
        if not box:
            raise SystemExit(f"{shot['file']}: spot {n} not found on the page ({mark}). "
                             "GitHub changed the page: update the shot list's selector.")
        marks.append({"x": box["x"], "y": box["y"], "w": box["width"], "h": box["height"],
                      "pad": mark.get("pad", 6), "right": mark.get("badge") == "right"})
    page.evaluate(DRAW, marks)
    out = os.path.join(SHOTS, shot["file"])
    page.screenshot(path=out)
    print("wrote", os.path.relpath(out, os.path.join(DOCS, "..")))


def main():
    rows = json.load(open(os.path.join(SHOTS, "shotlist.json"), encoding="utf-8"))["shots"]
    want = [a if a.endswith(".png") else a + ".png" for a in sys.argv[1:]]
    auto = [r for r in rows if r["kind"] == "AUTO" and (not want or r["file"] in want)]
    if want and not auto:
        raise SystemExit(f"No AUTO row named {want} in the shot list.")
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        ch = browser_channel()
        browser = p.chromium.launch(channel=ch) if ch else p.chromium.launch()
        # A new context is an empty, throw-away profile: signed out, no cookies, no history.
        ctx = browser.new_context(viewport={"width": 1280, "height": 900}, locale="en-US",
                                  timezone_id="UTC", color_scheme="light")
        page = ctx.new_page()
        for shot in auto:
            capture(page, shot)
        browser.close()
    for r in rows:
        if r["kind"] != "AUTO" and not os.path.exists(os.path.join(SHOTS, r["file"])):
            print(f"owner to capture ({r['kind']}): {r['file']} — {r['shows']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
