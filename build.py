"""Build the static GitHub Pages homepage using only the Python standard library."""

import json
from html import escape
from pathlib import Path
from string import Template

from content import BACKGROUND, LINKS, SERIES

ROOT = Path(__file__).resolve().parent
TEMPLATE = Template((ROOT / "templates" / "home.html").read_text(encoding="utf-8"))
ICONS = {
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.4 2.5 3.6 5.5 3.6 9s-1.2 6.5-3.6 9c-2.4-2.5-3.6-5.5-3.6-9s1.2-6.5 3.6-9Z"/>',
    "menu": '<path d="M3 6h18M3 12h18M3 18h18"/>',
    "scholar": '<path d="m2 9 10-5 10 5-10 5L2 9Zm4 2.2v5c3.5 3.1 8.5 3.1 12 0v-5M22 9v6"/>',
    "github": '<path fill="currentColor" stroke="none" d="M12 .9a11.1 11.1 0 0 0-3.51 21.64c.55.1.76-.24.76-.54v-2.06c-3.1.67-3.75-1.32-3.75-1.32-.5-1.27-1.23-1.61-1.23-1.61-1.01-.69.08-.68.08-.68 1.12.08 1.7 1.15 1.7 1.15 1 .17 1.74 2.05 3.25.85.1-.72.39-1.2.7-1.48-2.48-.28-5.09-1.24-5.09-5.51 0-1.22.44-2.21 1.14-2.99-.11-.29-.49-1.42.11-2.95 0 0 .93-.3 3.05 1.13a10.6 10.6 0 0 1 5.55 0c2.12-1.43 3.05-1.13 3.05-1.13.6 1.53.22 2.66.11 2.95.71.78 1.14 1.77 1.14 2.99 0 4.28-2.61 5.22-5.11 5.5.4.34.76 1.02.76 2.06V22c0 .31.2.65.77.54A11.1 11.1 0 0 0 12 .9Z"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m4 7 8 6 8-6"/>',
    "paper": '<path d="M6 3h8l4 4v14H6zM13 3v5h5M9 12h6M9 15.5h6"/>',
    "model": '<path d="m12 2 8.5 5v10L12 22l-8.5-5V7L12 2Zm-8 5 8 5 8-5M12 12v9"/>',
    "code": '<path d="m8 7-5 5 5 5m8-10 5 5-5 5m-3-13-2 16"/>',
    "briefcase": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V4h8v3M3 12c5 3 13 3 18 0M10 14h4"/>',
}


def icon(name):
    return f'<svg class="icon" aria-hidden="true" focusable="false"><use href="#i-{name}"></use></svg>'


def text_link(url, label, icon_name, style="resource"):
    return f'<a class="{style}" href="{escape(url)}">{icon(icon_name)}<span>{escape(label)}</span></a>'


def series_html():
    entries = []
    for index, item in enumerate(SERIES):
        latest = '<span class="latest">Latest</span>' if index == 0 else ''
        links = text_link(item["project"], "Project", "globe") + text_link(item["paper"], "Report", "paper")
        if item.get("models"):
            links += text_link(item["models"], "Models", "model")
        entries.append(f'''<article id="{item["id"]}" class="series-item">
          <div class="series-meta"><time datetime="{item["date"]}">{escape(item["label"])}</time>{latest}</div>
          <h3><a href="{escape(item["project"])}" title="{escape(item["title"])}">{escape(item["name"])}</a></h3>
          <p>{escape(item["description"])}</p><div class="resource-links">{links}</div>
        </article>''')
    return "\n".join(entries)


def publication_authors(paper):
    authors = paper["authors"]
    equal = paper.get("equal_contributors", [])

    def display(name):
        text = escape(name)
        if name == "Qingyu Liu":
            text = f"<strong>{text}</strong>"
        if name in equal:
            text += "<sup>*</sup>"
        return text

    full = ", ".join(display(name) for name in authors)
    if len(authors) <= 8:
        return f'<p class="authors">{full}</p>'
    indices = sorted({0, 1, 2, authors.index("Qingyu Liu"), len(authors) - 1})
    brief = []
    previous = -1
    for index in indices:
        if index > previous + 1:
            brief.append("…")
        brief.append(display(authors[index]))
        previous = index
    return (f'<p class="authors">{", ".join(brief)}</p><details class="all-authors">'
            f'<summary>All {len(authors)} authors</summary><p>{full}</p></details>')


def papers_html():
    papers = json.loads((ROOT / "publications.json").read_text(encoding="utf-8"))
    entries = []
    for paper in papers:
        actions = text_link(paper["paper"], "Paper", "paper")
        if paper.get("code"):
            actions += text_link(paper["code"], "Code", "code")
        status = f'<small>{escape(paper["status"])}</small>' if paper.get("status") else ''
        entries.append(f'''<li class="paper" data-area="{escape(paper["area"])}">
          <div class="publication-meta"><span>{escape(paper["venue"])}</span><time>{paper["year"]}</time>{status}</div>
          <div class="paper-detail"><h3><a href="{escape(paper["paper"])}">{escape(paper["title"])}</a></h3>
          {publication_authors(paper)}</div><div class="paper-actions">{actions}</div>
        </li>''')
    return "\n".join(entries)


def history_html():
    columns = []
    for section, entries in BACKGROUND.items():
        items = "".join(
            f'<li><span class="history-date">{escape(date)}</span>'
            f'<h4>{escape(name)}</h4><p>{escape(description)}</p></li>'
            for date, name, description in entries
        )
        symbol = icon("scholar" if section == "Education" else "briefcase")
        columns.append(f'<div class="history-column"><h3>{symbol}{escape(section)}</h3><ul>{items}</ul></div>')
    return "\n".join(columns)


def render_home():
    values = {k: escape(v) for k, v in LINKS.items()}
    symbols = "".join(f'<symbol viewBox="0 0 24 24" id="i-{name}">{paths}</symbol>' for name, paths in ICONS.items())
    values["svg_symbols"] = f'<svg xmlns="http://www.w3.org/2000/svg" class="svg-sprite" aria-hidden="true" focusable="false"><defs>{symbols}</defs></svg>'
    values.update({f"icon_{name}": icon(name) for name in ICONS})
    values["series_list"] = series_html()
    values["paper_list"] = papers_html()
    values["history"] = history_html()
    areas = {"all": "All", "agents": "AI agents", "forensics": "Image forensics", "federated": "Federated learning"}
    values["filters"] = "".join(
        f'<button type="button" data-filter="{area}" aria-pressed="{str(area == "all").lower()}">{label}</button>'
        for area, label in areas.items()
    )
    (ROOT / "docs" / "index.html").write_text(TEMPLATE.substitute(values), encoding="utf-8")


if __name__ == "__main__":
    render_home()
