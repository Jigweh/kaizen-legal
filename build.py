#!/usr/bin/env python3
"""Turns the Markdown in this folder into the pages GitHub Pages serves.

Deliberately dependency-free: these pages have to be rebuildable years
from now from a checkout and a Python that happens to be on the machine, with
no package to install and nothing to go stale.
"""
import html
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="robots" content="index, follow">
<style>
  :root {{ color-scheme: dark; }}
  body {{
    margin: 0 auto; padding: 48px 22px 120px; max-width: 42rem;
    background: #0D0E11; color: #E8E9ED;
    font: 16px/1.65 -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
  }}
  h1 {{ font-size: 1.9rem; line-height: 1.2; margin: 0 0 6px; letter-spacing: -0.02em; }}
  h2 {{ font-size: 1.15rem; margin: 2.4em 0 0.6em; letter-spacing: -0.01em; }}
  p, li {{ color: #BFC3CC; }}
  strong {{ color: #E8E9ED; }}
  a {{ color: #7C83F7; }}
  ul {{ padding-left: 1.1rem; }}
  li {{ margin: 0.45em 0; }}
  hr {{ border: 0; border-top: 1px solid #23252C; margin: 3rem 0 1.5rem; }}
  footer {{ color: #6C7280; font-size: 0.85rem; }}
  footer a {{ color: #6C7280; }}
</style>
</head>
<body>
{body}
<hr>
<footer>{footer}</footer>
</body>
</html>
"""


def inline(text: str) -> str:
    text = html.escape(text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"&lt;(https?://[^&]+)&gt;", r'<a href="\1">\1</a>', text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    return text


def convert(markdown: str) -> str:
    out, paragraph, in_list = [], [], False

    def flush():
        nonlocal paragraph
        if paragraph:
            out.append("<p>" + inline(" ".join(paragraph)) + "</p>")
            paragraph = []

    def close_list():
        nonlocal in_list
        if in_list:
            out.append("</ul>")
            in_list = False

    for raw in markdown.splitlines():
        line = raw.rstrip()
        if not line.strip():
            flush()
            close_list()
        elif line.startswith("## "):
            flush(); close_list()
            out.append(f"<h2>{inline(line[3:])}</h2>")
        elif line.startswith("# "):
            flush(); close_list()
            out.append(f"<h1>{inline(line[2:])}</h1>")
        elif line.startswith("- "):
            flush()
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"<li>{inline(line[2:])}</li>")
        elif in_list and line.startswith("  "):
            out[-1] = out[-1][:-5] + " " + inline(line.strip()) + "</li>"
        else:
            paragraph.append(line.strip())
    flush(); close_list()
    return "\n".join(out)


def build(source: str, target: str, title: str, footer: str) -> None:
    text = (HERE / source).read_text()
    unfilled = [token for token in ("CONTACT_EMAIL", "PUBLISHER_NAME", "PRIVACY_URL") if token in text]
    if unfilled:
        print(f"  ! {source} still contains {', '.join(unfilled)}", file=sys.stderr)
    (HERE / target).write_text(PAGE.format(title=title, body=convert(text), footer=footer))
    print(f"  {source} -> {target}")


# Source, output, page title, and the other two pages linked in the footer.
PAGES = [
    ("privacy.md", "privacy.html", "Kaizen — Privacy Policy", ["terms", "support"]),
    ("terms.md", "terms.html", "Kaizen — Terms of Service", ["privacy", "support"]),
    ("support.md", "support.html", "Kaizen — Support", ["privacy", "terms"]),
]

NAMES = {
    "privacy": "Privacy Policy",
    "terms": "Terms of Service",
    "support": "Support",
}


def footer_for(others: list[str]) -> str:
    links = " · ".join(f'<a href="{name}.html">{NAMES[name]}</a>' for name in others)
    return f"Kaizen · {links}"


if __name__ == "__main__":
    for source, target, title, others in PAGES:
        build(source, target, title, footer_for(others))

    listing = "".join(
        f'<li><a href="{target}">{NAMES[source[:-3]]}</a></li>'
        for source, target, _, _ in PAGES
    )
    (HERE / "index.html").write_text(PAGE.format(
        title="Kaizen",
        body='<h1>Kaizen</h1><p>Lower your screen time gradually, enforced by iOS.</p>'
             f'<ul>{listing}</ul>',
        footer="&nbsp;"))
    print("  index.html")
