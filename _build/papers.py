"""Build the 'paper explained' pages in ../papers/ from the PAPERS list.

Run:  python _build/papers.py   (from the site folder)
Add a paper: append a dict to PAPERS, run, commit. The home page "Latest"
list is maintained by hand in index.html.
"""
import html
import json
import pathlib
import re
import urllib.parse

SITE = "https://multiomics.co.uk"
LAB = {"von Kriegsheim A", "Khan ZA", "Chutoe C", "Marques Junior J", "Marques Junior JG",
       "Marques JG", "Al Siyabi H", "Pednekar C", "Abualetham N", "Habeeb M",
       "Alharbi M", "Alkhater A", "Smith A", "Asselborn C", "Makar AN", "Jennings C", "Wills J"}

PAPERS = [
    {
        "slug": "jmjd5-isy1-prmt6",
        "date": "2026-12-22", "date_text": "22 December 2026",
        "journal": "Cell Reports", "doi": "10.1016/j.celrep.2026.118326",
        "title": "JMJD5 regulates metabolism by hydroxylating ISY1, and regulating the arginine methyltransferase PRMT6",
        "short": "How JMJD5 changes histones without being a histone demethylase",
        "one": "JMJD5 was first described as a histone demethylase, but later evidence pointed elsewhere. We found that it can act one step removed, by hydroxylating a protein called ISY1 that keeps the methyltransferase PRMT6 in check.",
        "image": "jmjd5-isy1-oxygen.png",
        "figure": {
            "alt": "Mass spectrum of an ISY1 peptide after incubation with JMJD5. A small cluster of peaks near 3,545 Da is the unmodified peptide; a much larger cluster 15.99 Da heavier is the hydroxylated form. Below, the pathway from JMJD5 to ISY1, PRMT6 and histone methylation.",
            "caption": "After an hour with purified JMJD5, most of the ISY1 peptide has gained one oxygen atom. Data from Figure 3G of the paper.",
        },
        "summary": [
            "JMJD5, also called KDM8, has been a puzzle for more than fifteen years. It was first reported to remove methyl groups from histones, the proteins that package DNA, and cells without it do show altered histone methylation. But its structure and chemistry place it among the enzymes that add oxygen to proteins, not those that demethylate them. So how does it affect histones?",
            "To find out what JMJD5 acts on, we trapped it in cells while it was bound to its targets and identified them by mass spectrometry. One protein stood out: ISY1, part of the RNA-splicing machinery. JMJD5 adds a single oxygen atom to one arginine, the third amino acid of ISY1. Earlier candidates had been modified in the test tube but not confirmed in cells. We found this mark on the cells' own ISY1, and it dropped when JMJD5 was removed. To our knowledge, that makes ISY1 the first physiological substrate identified for JMJD5.",
            "It also led us to a signalling pathway. Once hydroxylated, ISY1 binds PRMT6, an enzyme that methylates arginines, including one on histone H3. Without JMJD5 that interaction is lost and arginine methylation rises. Deleting PRMT6 as well reversed the rise, along with about half of the protein changes and part of the change in several histone marks, including H3K36me2, the mark JMJD5 was first thought to remove. JMJD5 can therefore influence histones indirectly, through PRMT6.",
            "Two collaborations were central to this. With [Chris Schofield's group](https://schofield.chem.ox.ac.uk/) in Oxford, we showed in vitro that purified JMJD5 hydroxylates ISY1 directly, at exactly that arginine. With [Luke Boulter's group](https://institute-genetics-cancer.ed.ac.uk/research/research-groups-a-z/boulter-group) here at the Institute of Genetics and Cancer, we took the question into the mouse liver. In a fast-growing liver cancer model, losing Jmjd5 raised arginine methylation and rewired one-carbon, amino acid and lipid metabolism, much as in human cells.",
            "Tumours without Jmjd5 also grew less. That was unexpected, because in patients low JMJD5 goes with poorer survival, and a slower-growing model will be needed to understand the difference. We also still need to work out exactly how ISY1 restrains PRMT6, and whether liver cancers with low JMJD5 are sensitive to PRMT6 inhibitors.",
            "Abu Zaid Khan and Chartinun Chutoe are joint first authors. The work formed the core of Abu Zaid's PhD, funded by the Melville Trust for the Care and Cure of Cancer and co-supervised by Luke Boulter.",
        ],
        "authors": "Khan ZA, Chutoe C, Marques Junior J, Jarman EJ, Gradinaru A, Tumber A, Salah E, Lee M, Al Siyabi H, Gautier P, Pednekar C, Wheeler A, Schofield CJ, Boulter L, von Kriegsheim A",
        "thread": "Hydroxylation and tumour initiation",
    },
    {
        "slug": "molidustat-gstp1-phd2",
        "date": "2026-11-10", "date_text": "10 November 2026",
        "journal": "eLife", "doi": "10.7554/eLife.110991",
        "title": "Molidustat targets a synthetic lethal vulnerability in APC-mutant colorectal cancer through GSTP1 and PHD2 co-inhibition",
        "short": "A drug's hidden second target reveals a weak point in colorectal cancer",
        "one": "Molidustat kills APC-mutant colorectal cancer cells because it blocks two enzymes at once, PHD2 and an unexpected off-target, GSTP1.",
        "summary": [
            "Molidustat was developed to block PHD2, an oxygen-sensing enzyme, and PHD inhibitors have been explored as treatments for colorectal cancer. By chance we noticed that it kills human colorectal cancer cells carrying mutations in APC, the gene most often mutated in this cancer. Removing PHD2 alone did not, so the drug had to be hitting something else.",
            "Using thermal proteome profiling and chemical proteomics, mass spectrometry methods that reveal which proteins a drug binds, we identified the detoxifying enzyme GSTP1 as a previously unknown target and showed that Molidustat directly inhibits it. Losing PHD2 and GSTP1 together, but not either alone, suppressed cell division, switched on cell-death signalling and disrupted cell energy and metabolism.",
            "Mouse intestinal organoids with APC mutations were selectively sensitive to Molidustat, which hydroxylase inhibition alone did not reproduce. The two enzymes form a synthetic-lethal pair: a vulnerability that may be exploitable in a subset of colorectal cancers.",
            "The work was done with [Kevin Myant's group](https://institute-genetics-cancer.ed.ac.uk/research/research-groups-a-z/myant-group) and [Asier Unciti-Broceta's group](https://institute-genetics-cancer.ed.ac.uk/research/research-groups-a-z/unciti-broceta-group) at the IGC.",
        ],
        "authors": "Asselborn C, Makar AN, Marques Junior JG, Akan AB, Yiapanas A, Jennings C, Perez-Lopez A, Wills J, Unciti-Broceta A, Myant KB, von Kriegsheim A",
        "thread": "Hydroxylation and tumour initiation",
    },
    {
        "slug": "fixed-single-cell-proteomics",
        "date": "2025-06-19", "date_text": "19 June 2025",
        "journal": "Journal of Proteome Research", "doi": "10.1021/acs.jproteome.5c00268",
        "title": "Overcoming preservation challenges to enable single-cell proteomics of fixed cells and tissue samples with retained proteome integrity",
        "short": "Single-cell proteomics from preserved cells and tissue",
        "one": "Cells and tissue can be preserved and shipped for single-cell proteomics without losing proteome quality, opening the method to labs without their own instruments.",
        "summary": [
            "Single-cell proteomics can now measure several thousand proteins in each of hundreds of individual cells. But few labs have the instruments and expertise, and samples are hard to get to a specialist facility in good condition.",
            "We compared ways of preserving cells so they can be stored and transported, first in cultured cells and then, for the first time, in preserved tissue from a mouse model. With optimised preparation upstream of the mass spectrometer, both preserved cells and tissues gave robust single-cell proteome data.",
            "Preserved samples make single-cell proteomics practical for groups that send their material to a facility, and for studies of rare or mixed cell populations where every cell counts.",
            "The work was done with [Simon Wilkinson's group](https://institute-genetics-cancer.ed.ac.uk/research/research-groups-a-z/wilkinson-group) at the IGC and colleagues at the Cancer Research UK Scotland Centre in Glasgow.",
        ],
        "authors": "Makar AN, Holkham J, Lilla S, Wilkinson S, von Kriegsheim A",
        "thread": "Single-cell and spatial proteomics",
    },
    {
        "slug": "aircraft-noise-heart-metabolism",
        "date": "2025-04-25", "date_text": "25 April 2025",
        "journal": "Science of the Total Environment", "doi": "10.1016/j.scitotenv.2025.179484",
        "title": "Short-term aircraft noise stress induces a fundamental metabolic shift in heart proteome and metabolome that bears the hallmarks of cardiovascular disease",
        "short": "Four days of aircraft noise shifts heart metabolism towards disease",
        "one": "Within four days, aircraft noise pushes the mouse heart's metabolism into a pattern seen in failing hearts, driven by reactive oxygen species.",
        "summary": [
            "Aircraft noise is a known risk factor for heart disease, stroke and diabetes, but what noise does to the heart at the molecular level is largely unknown.",
            "With Andreas Daiber and Thomas Münzel's cardiology group at the University Medical Center Mainz and [Cormac Taylor](https://people.ucd.ie/cormac.taylor) at University College Dublin, we exposed mice to aircraft noise for four days and measured the proteins and metabolites in their hearts. The heart had already shifted away from making energy by burning fatty acids in mitochondria and towards glycolysis, with its end-product lactate building up. The pattern resembles what is seen in failing and ischaemic hearts.",
            "Mice lacking NOX-2, an enzyme that produces reactive oxygen species, were protected, pointing to oxidative stress as the driver. The results show how quickly an everyday environmental stressor can push heart metabolism towards a disease-like state.",
        ],
        "authors": "Marques JG, Kuntic M, Krishnankutty R, Rodriguez Blanco G, Malkov M, Frenis K, Wills J, Shokry E, Li Mow Chee F, Taylor CT, Munzel T, Daiber A, von Kriegsheim A",
        "thread": "Microenvironment and metabolism",
    },
]

e = html.escape
IGC = "https://institute-genetics-cancer.ed.ac.uk/research/research-groups-a-z/"


def md(t):
    """Escape t, then turn [text](https://...) into links."""
    return re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', e(t))


def authors_html(a):
    out = []
    for name in a.split(", "):
        out.append(f"<b>{e(name)}</b>" if name in LAB else e(name))
    return ", ".join(out)


def page(p):
    url = f"{SITE}/papers/{p['slug']}.html"
    q = urllib.parse.quote
    li = "https://www.linkedin.com/sharing/share-offsite/?url=" + q(url, safe="")
    bs = "https://bsky.app/intent/compose?text=" + q(f"{p['short']} {url}", safe="")
    paras = "\n".join(f"<p>{md(x)}</p>" for x in p["summary"])
    fig = p.get("figure")
    figure = (f'<figure><img src="../images/{p["image"]}" width="1200" height="630" alt="{e(fig["alt"])}">'
              f'<figcaption>{e(fig["caption"])}</figcaption></figure>\n') if fig else ""
    ld = json.dumps({
        "@context": "https://schema.org", "@type": "ScholarlyArticle",
        "headline": p["title"], "alternativeHeadline": p["short"], "description": p["one"],
        "datePublished": p["date"], "url": url, "mainEntityOfPage": url,
        "sameAs": f"https://doi.org/{p['doi']}",
        "identifier": {"@type": "PropertyValue", "propertyID": "DOI", "value": p["doi"]},
        "isPartOf": {"@type": "Periodical", "name": p["journal"]},
        "author": [{"@type": "Person", "name": n} for n in p["authors"].split(", ")],
        "about": p["thread"], "image": f"{SITE}/images/{p.get('image', 'og.jpg')}",
        "publisher": {"@type": "ResearchOrganization", "name": "von Kriegsheim Lab", "url": SITE + "/"},
    }, ensure_ascii=False).replace("</", "<\\/")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(p['short'])} | von Kriegsheim Lab</title>
<meta name="description" content="{e(p['one'])}">
<link rel="canonical" href="{url}">
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<meta name="author" content="von Kriegsheim Lab, University of Edinburgh">
<script type="application/ld+json">{ld}</script>
<meta property="og:type" content="article">
<meta property="og:site_name" content="von Kriegsheim Lab">
<meta property="og:title" content="{e(p['short'])}">
<meta property="og:description" content="{e(p['one'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/images/{p.get('image','og.jpg')}">
<meta property="article:published_time" content="{p['date']}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@500;700&family=Red+Hat+Text:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="paper.css">
</head>
<body>
<header class="top"><div class="wrap"><a class="brand" href="../index.html">von Kriegsheim Lab</a><a class="back" href="../index.html#latest">All news</a></div></header>
<main class="band"><article class="wrap">
<p class="meta"><time datetime="{p['date']}">{e(p['date_text'])}</time> · {e(p['journal'])} · {e(p['thread'])}</p>
<h1>{e(p['short'])}</h1>
<p class="one">{e(p['one'])}</p>
{figure}<h2>Paper explained</h2>
{paras}
<div class="ref">
<p class="t">{e(p['title'])}</p>
<p class="au">{authors_html(p['authors'])}</p>
<p><i>{e(p['journal'])}</i>, {e(p['date_text'][-4:])} · <a href="https://doi.org/{e(p['doi'])}">doi.org/{e(p['doi'])}</a></p>
</div>
<div class="share" aria-label="Share this page">
<a class="li" href="{e(li)}">Share on LinkedIn</a>
<a href="{e(bs)}">Share on Bluesky</a>
<button type="button" id="copy">Copy link</button>
</div>
</article></main>
<footer class="band"><div class="wrap"><a href="../index.html">multiomics.co.uk</a> · <a href="https://www.linkedin.com/in/alexander-von-kriegsheim-7ba6303/">LinkedIn</a> · <a href="mailto:lab@multiomics.co.uk">lab@multiomics.co.uk</a></div></footer>
<script>{{const b=document.getElementById("copy");b.addEventListener("click",async()=>{{try{{await navigator.clipboard.writeText("{url}");b.textContent="Link copied"}}catch(err){{b.textContent="{url}"}}}})}}</script>
</body>
</html>
"""


CSS = """:root{color-scheme:light dark;--bg:light-dark(#ffffff,#070f26);--ink:light-dark(#101828,#e8ecf5);--soft:light-dark(#4a5568,#a9b4c9);--rule:light-dark(#dde2ec,#1f2d52);--panel:light-dark(#f3f5fa,#0d1a3d);--ox:#0b1f4b;--mag:#e0115f;--link:light-dark(#b80d4e,#ff5c94)}
:root[data-theme=light]{color-scheme:light}
:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 "Red Hat Text",system-ui,sans-serif;overflow-x:clip}
a{color:var(--link);text-underline-offset:3px}
.wrap{max-width:760px;margin:0 auto}
.band{padding:clamp(28px,5vw,56px) max(5vw,16px)}
.top{background:var(--ox);padding:12px max(5vw,16px)}
.top .wrap{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;max-width:1240px}
.brand{font:700 18px "Red Hat Display",sans-serif;color:#fff;text-decoration:none}
.back{color:#d5dcf0}
h1,h2{font-family:"Red Hat Display",system-ui,sans-serif;letter-spacing:-.02em;line-height:1.1;text-wrap:balance}
h1{font-size:clamp(30px,4.4vw,44px);margin:8px 0 16px}
h2{font-size:22px;margin:32px 0 10px}
.meta{color:var(--soft);font-size:15px;margin:0}
.one{font-size:20px;line-height:1.5;border-left:4px solid var(--mag);padding-left:16px}
figure{margin:28px 0}
figure img{display:block;width:100%;height:auto;border:1px solid var(--rule);border-radius:10px}
figcaption{color:var(--soft);font-size:14px;margin-top:8px}
.ref{background:var(--panel);border:1px solid var(--rule);border-radius:10px;padding:18px 20px;margin-top:28px;font-size:15px}
.ref p{margin:0 0 8px}
.ref .t{font-weight:700;font-size:16px}
.au{color:var(--soft)}
.au b{color:var(--ink)}
.share{display:flex;flex-wrap:wrap;gap:10px;margin-top:24px}
.share a,.share button{display:inline-block;padding:10px 16px;min-height:44px;border:1px solid var(--rule);border-radius:22px;background:var(--bg);color:var(--ink);font:500 15px "Red Hat Text",sans-serif;text-decoration:none;cursor:pointer}
.share a.li{background:#0a66c2;border-color:#0a66c2;color:#fff}
footer{border-top:1px solid var(--rule);color:var(--soft);font-size:14px}
"""

if __name__ == "__main__":
    root = pathlib.Path(__file__).resolve().parent.parent
    out = root / "papers"
    out.mkdir(exist_ok=True)
    (out / "paper.css").write_text(CSS, encoding="utf-8")
    for p in PAPERS:
        if p.get("draft"):
            continue
        (out / f"{p['slug']}.html").write_text(page(p), encoding="utf-8")
        print("wrote", p["slug"])
