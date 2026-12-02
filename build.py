"""Build the two static GitHub Pages documents using only Python's standard library."""

from html import escape
from pathlib import Path
from string import Template
from urllib.parse import quote

from content import BACKGROUND, COPY, LINKS, PAPERS, SERIES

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


def series_html(lang, labels):
    entries = []
    for item in SERIES:
        links = text_link(item["project"], labels["project_label"], "globe")
        links += text_link(item["paper"], labels["report_label"], "paper")
        entries.append(f'''<article class="series-item">
          <time datetime="{item["date"]}">{escape(item[lang + "_date"])}</time>
          <h3 lang="en"><a href="{item["project"]}">{escape(item["name"])}</a></h3>
          <p>{escape(item[lang])}</p><div class="resource-links">{links}</div>
        </article>''')
    return "\n".join(entries)


def papers_html(lang, labels):
    entries = []
    for paper in PAPERS:
        authors = []
        for author in paper["authors"]:
            name = author.rstrip("*")
            inline = escape(name)
            if name == "Qingyu Liu":
                inline = f"<strong>{inline}</strong>"
            if name != author:
                inline += "<sup>*</sup>"
            authors.append(inline)
        authors_text = ", ".join(authors) + (", et al." if lang == "en" else " 等")
        actions = text_link(paper["paper"], labels["report_label"], "paper")
        if "code" in paper:
            actions += text_link(paper["code"], labels["code"], "code")
        entries.append(f'''<li class="paper" data-area="{paper["area"]}">
          <div class="publication-meta"><span>{escape(paper["venue"])}</span><time>{paper["year"]}</time></div>
          <div class="paper-detail"><h3 lang="en"><a href="{escape(paper["paper"])}">{escape(paper["title"])}</a></h3>
          <p class="authors">{authors_text}</p></div>
          <div class="paper-actions">{actions}</div>
        </li>''')
    return "\n".join(entries)


def history_html(lang, labels):
    columns = []
    for section, entries in BACKGROUND[lang].items():
        items = "".join(
            f'<li><span class="history-date">{escape(date)}</span>'
            f'<h4>{escape(name)}</h4><p>{escape(description)}</p></li>'
            for date, name, description in entries
        )
        symbol = icon("scholar" if section == "education" else "briefcase")
        columns.append(f'<div class="history-column"><h3>{symbol}{escape(labels[section])}</h3><ul>{items}</ul></div>')
    return "\n".join(columns)


def render_home(lang, output):
    labels = COPY[lang]
    values = {k: escape(v) for k, v in (LINKS | labels).items()}
    values["bio"] = values["bio"].format(agentdog='<a href="#agentdog2" lang="en">AgentDoG2</a>')
    symbols = "".join(f'<symbol viewBox="0 0 24 24" id="i-{name}">{paths}</symbol>' for name, paths in ICONS.items())
    values["svg_symbols"] = f'<svg xmlns="http://www.w3.org/2000/svg" class="svg-sprite" aria-hidden="true" focusable="false"><defs>{symbols}</defs></svg>'
    values.update({f"icon_{name}": icon(name) for name in ICONS})
    values["series_list"] = series_html(lang, labels)
    values["paper_list"] = papers_html(lang, labels)
    values["history"] = history_html(lang, labels)
    values["filters"] = "".join(
        f'<button type="button" data-filter="{area}" aria-pressed="{str(area == "all").lower()}">{escape(labels[area])}</button>'
        for area in ("all", "agents", "forensics", "federated")
    )
    subject = "AI agent safety research internship" if lang == "en" else "智能体安全研究实习"
    values["intern_mailto"] = f'mailto:{LINKS["email"]}?subject={quote(subject)}'
    (ROOT / "docs" / output).write_text(TEMPLATE.substitute(values), encoding="utf-8")


if __name__ == "__main__":
    render_home("en", "index.html")
    render_home("zh", "zh.html")
