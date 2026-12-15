"""Build index.html from index.md for the guides in this folder's GUIDES list.

Needs the `markdown` package: pip install markdown
Run from the repo root: python3 assets/render/build_pages.py
"""
import html
import pathlib
import re

import markdown

ROOT = pathlib.Path(__file__).resolve().parents[2]

GUIDES = {
    "agent-setup": "How our outbound runs on a few systems with clear jobs: the lanes, where everything lives, how a draft goes out, and the weekly routines. A human approves every draft.",
    "linkedin-outreach-system": "Our LinkedIn outreach setup: accounts, proxies, profile prep, warm-up, the connection and message flow, follow ups, and how we handle limits and restrictions.",
}

STYLE = """    :root { color-scheme: light; }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      background: #fff;
      color: #1a1a1a;
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      line-height: 1.55;
    }
    article {
      max-width: 40rem;
      margin: 0 auto;
      padding: 1.5rem 1.25rem 0.5rem;
    }
    h1 {
      font-size: 1.7rem;
      line-height: 1.25;
      font-weight: 650;
      margin: 0 0 1rem;
    }
    h2 {
      font-size: 1.2rem;
      line-height: 1.3;
      font-weight: 650;
      margin: 2rem 0 0.6rem;
    }
    p, li { font-size: 1.05rem; }
    p { margin: 0 0 1rem; }
    ul, ol { margin: 0 0 1rem; padding-left: 1.25rem; }
    li + li { margin-top: 0.35rem; }
    pre {
      background: #f6f6f4;
      border: 1px solid #e4e4e4;
      border-radius: 8px;
      padding: 0.9rem 1rem;
      margin: 0 0 1rem;
      overflow-x: auto;
    }
    code {
      font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
      font-size: 0.92rem;
      white-space: pre-wrap;
      word-break: break-word;
    }
    .tablewrap { overflow-x: auto; margin: 0 0 1rem; }
    table { border-collapse: collapse; width: 100%; font-size: 0.97rem; }
    th, td { border: 1px solid #e4e4e4; padding: 0.4rem 0.6rem; text-align: left; vertical-align: top; }
    th { background: #f6f6f4; }
    img { display: block; max-width: 100%; height: auto; margin: 0.5rem 0 1.25rem; border: 1px solid #e4e4e4; border-radius: 8px; }
    a { color: #0b57d0; word-break: break-word; }
    footer {
      max-width: 40rem;
      margin: 0 auto;
      padding: 1.5rem 1.25rem 2.5rem;
      color: #5c5c5c;
      font-size: 0.85rem;
    }
    footer a { color: #5c5c5c; }"""

FOOTER = '    by <a href="https://x.com/itzSaasified">@itzSaasified</a> &middot; <a href="https://www.arnies.ai">arnies.ai</a>'


def build(slug, description):
    src = (ROOT / slug / "index.md").read_text()
    lines = src.rstrip().splitlines()
    assert lines[-1].startswith("by @itzSaasified"), "footer line expected last"
    title = lines[0].lstrip("# ").strip()
    body = markdown.markdown("\n".join(lines[:-1]), extensions=["tables", "fenced_code"])
    body = body.replace("<table>", '<div class="tablewrap">\n<table>').replace("</table>", "</table>\n</div>")
    body = re.sub(r'<img alt="([^"]*)" src="([^"]*)" />', r'<a href="\2"><img src="\2" alt="\1" width="1600" loading="lazy"></a>', body)
    body = re.sub(r"<p>(<a [^>]+><img [^>]+></a>)</p>", r"\1", body)
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(description)}">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(description)}">
  <meta property="og:image" content="https://jamakzai12.github.io/arnie-public/{slug}/post-image.png">
  <meta name="twitter:card" content="summary_large_image">
  <style>
{STYLE}
  </style>
</head>
<body>
  <article>
{body}
  </article>
  <footer>
{FOOTER}
  </footer>
</body>
</html>
"""
    (ROOT / slug / "index.html").write_text(page)
    print("wrote", slug + "/index.html")


if __name__ == "__main__":
    for slug, description in GUIDES.items():
        build(slug, description)
