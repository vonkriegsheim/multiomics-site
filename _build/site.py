"""Fill the generated parts of index.html from _build/site_data.json, and write sitemap.xml.

Run from the site folder:  python _build/site.py   (then python _build/papers.py)
Edit the lists (news, publications, team, alumni, collaborators) in site_data.json only.
Each list lands between <!--gen:NAME--> and <!--/gen:NAME--> markers in index.html,
as plain HTML so search engines read it without running JavaScript.
"""
import datetime
import html
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://multiomics.co.uk"
e = html.escape


def news(d):
    return "".join(
        f'<a class="card" href="{e(u)}"><time datetime="{e(iso)}">{e(dt)}</time>'
        f"<b>{e(t)}</b><span>{e(j)}</span><i>Paper explained</i></a>"
        for iso, dt, t, j, u in d)


def pubs(d):
    return "".join(
        f'<li><span class="yr">{e(y)}</span><div><a class="t" href="https://doi.org/{e(doi)}">{e(t)}</a>'
        f'<div class="j">{e(j)}</div></div></li>' for y, t, j, doi in d)


def people(d):
    out = []
    for row in d:
        n, r = row[0], row[1]
        u = row[2] if len(row) > 2 else ""
        name = f'<a href="{e(u)}">{e(n)}</a>' if u else e(n)
        out.append(f"<li>{name}<span>{e(r)}</span></li>")
    return "".join(out)


def profiles(d):
    out = []
    for p in d:
        initials = "".join(w[0] for w in p["name"].split())
        pic = (f'<img src="{e(p["photo"])}" width="400" height="400" alt="{e(p["name"])}" loading="lazy">' if p["photo"]
               else f'<div class="mono" aria-hidden="true">{e(initials)}</div>')
        links = "".join(f'<a href="{e(u)}" aria-label="{e(p["name"])} on {e(t)}">{e(t)}</a>' for t, u in p["links"])
        out.append(f'<li>{pic}<div><h4>{e(p["name"])}</h4><p class="role">{e(p["role"])}</p>'
                   f'<p>{e(p["work"])}</p><p class="bio">{e(p["about"])}</p>'
                   + (f'<p class="pl">{links}</p>' if links else "") + "</div></li>")
    return "".join(out)


def collab(d):
    return "".join(
        f'<div class="cg"><h3>{e(g)}</h3><ul class="collab">'
        + "".join(f'<li><a href="{e(u)}">{e(n)}</a><span>{e(o)}</span></li>' for n, o, u in rows)
        + "</ul></div>" for g, rows in d)


def main():
    data = json.loads((ROOT / "_build" / "site_data.json").read_text(encoding="utf-8"))
    idx = ROOT / "index.html"
    s = idx.read_text(encoding="utf-8")
    parts = {"news": news(data["news"]), "pubs": pubs(data["pubs"]), "team": people(data["team"]), "profiles": profiles(data["profiles"]),
             "alumni": people(data["alumni"]), "collab": collab(data["collab"])}
    for k, v in parts.items():
        s, n = re.subn(rf"(<!--gen:{k}-->).*?(<!--/gen:{k}-->)", lambda m: m.group(1) + v + m.group(2), s, flags=re.S)
        assert n == 1, k
    idx.write_text(s, encoding="utf-8")

    today = datetime.date.today().isoformat()
    urls = [(f"{SITE}/", today)] + [
        (f"{SITE}/{u}", iso) for iso, _, _, _, u in data["news"] if u.startswith("papers/")]
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{e(u)}</loc><lastmod>{d}</lastmod></url>\n" for u, d in urls)
        + "</urlset>\n", encoding="utf-8")
    print("index.html and sitemap.xml updated")


if __name__ == "__main__":
    main()
