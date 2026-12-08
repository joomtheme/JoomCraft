"""Build a bilingual review-only static gallery from the pinned CI evidence."""
import argparse
import hashlib
from html import escape
from html.parser import HTMLParser
import json
from pathlib import Path
import shutil
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
EVIDENCE = json.loads((ROOT / "evidence.json").read_text())
REPO = "https://github.com/" + EVIDENCE["repository"]
RUN = REPO + "/actions/runs/" + str(EVIDENCE["run"])
SOURCE = REPO + "/tree/" + EVIDENCE["revision"]
WIDTHS = (320, 375, 390, 768, 1024, 1280, 1440, 1920)
IMAGES = ("1440.png", "375.png", "routes/article-1-1440.png", "routes/article-1-375.png")
NAMES = ("home-desktop.png", "home-mobile.png", "article-desktop.png", "article-mobile.png")
DESIGNS = {
    "editorial": ("Fieldnotes", "Editorial", "Editoryal",
                  "A warm editorial canvas, serif headlines and a lead-story rhythm.",
                  "Sıcak bir yayın zemini, serif başlıklar ve öne çıkan makale düzeni."),
    "institutional": ("Civic Studio", "Institutional", "Kurumsal",
                       "A service-first layout with strong hierarchy and a dark lead panel.",
                       "Belirgin hiyerarşi ve koyu ana panel ile hizmet odaklı düzen."),
    "documentation": ("Workshop Docs", "Documentation", "Dokümantasyon",
                       "A dedicated navigation rail, readable articles and code blocks.",
                       "Ayrı gezinme alanı, okunabilir makaleler ve kod blokları."),
}

def require(condition, message):
    if not condition:
        raise ValueError(message)

def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))

def verify_report(folder, variant, major):
    runtime = read_json(folder / "showcase-runtime.json")
    browser = read_json(folder / "showcase-browser/report.json")
    versions = runtime["versions"]
    require(runtime["outcome"] == browser["outcome"] == "pass", "Nonpassing evidence")
    require(runtime["template"] == variant, "Template identity mismatch")
    require(versions["joomla"] == {"5":"5.4.12","6":"6.2.2"}[major], "CMS mismatch")
    require(versions["php"] == {"5":"8.3.37","6":"8.4.28"}[major], "PHP mismatch")
    require(versions["database"] == "11.4.14-MariaDB-ubu2404", "Database mismatch")
    require(tuple(row["width"] for row in browser["viewports"]) == WIDTHS, "Viewport mismatch")
    for row in browser["viewports"]:
        require(len(row["checks"]) == 7 and {c["id"] for c in row["checks"]} ==
                {f"BR-00{i}" for i in range(1,8)}, "Incomplete browser checks")
        require(all(c["status"] == "pass" for c in row["checks"]), "Failed browser check")
        axe = next(c for c in row["checks"] if c["id"] == "BR-005")
        require(not axe["violations"] and not axe["incomplete_rules"], "Unresolved axe evidence")
    routes = runtime["showcase_routes"]
    require(len(routes) == 6 and {(r["viewport"], r["article"]) for r in routes} ==
            {(w,a) for w in (375,1440) for a in (1,2,3)} and
            all(r["status"] == "pass" for r in routes), "Missing article routes")
    require(all(c["status"] == "pass" for c in runtime["checks"]), "Failed runtime check")
    require(all(v["platform"] == "linux/amd64" for v in runtime["image_provenance"].values()),
            "Platform mismatch")
    return {"joomla":versions["joomla"],"php":versions["php"],
            "database":versions["database"],"chromium":browser["browser"],
            "homepage_checks":56,"article_checks":6}

def page(lang, slug, title, content):
    tr = lang == "tr"
    prefix = "../" if tr else ""
    other = prefix + slug if tr else "tr/" + slug
    alt = "English" if tr else "Türkçe"
    home = "Ana sayfa" if tr else "Home"
    skills = "Beceriler" if tr else "Skills"
    start = "Başlangıç" if tr else "Get started"
    docs = "Belgeler" if tr else "Documentation"
    evidence = "Kanıtlar" if tr else "Evidence"
    preview = "Geliştirme önizlemesi · Yayınlanmadı" if tr else "Development preview · Not released"
    skip = "Ana içeriğe geç" if tr else "Skip to main content"
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>{escape(title)} — JoomCraft</title>
<link rel="stylesheet" href="{prefix}style.css"></head><body>
<a class="skip" href="#main">{skip}</a>
<header class="shell header"><a class="wordmark" href="index.html">JoomCraft<span>.</span></a>
<nav aria-label="{'Ana gezinme' if tr else 'Main navigation'}">
<a href="index.html">{home}</a><a href="skills.html">{skills}</a><a href="start.html">{start}</a>
<a href="docs.html">{docs}</a><a href="evidence.html">{evidence}</a><a href="{REPO}">GitHub</a>
<a href="{other}" lang="{'en' if tr else 'tr'}" hreflang="{'en' if tr else 'tr'}">{alt}</a></nav></header>
<main id="main" tabindex="-1" class="shell"><p class="eyebrow">{preview}</p>{content}</main>
<footer class="shell footer"><p>Born in Türkiye. Built for the world.</p><p><a href="https://joomlatr.org">Joomla! Türkiye</a> · <a href="{prefix}LICENSE">GPL v2</a> · {'Resmî onay iddiası yoktur.' if tr else 'No official endorsement is implied.'}</p></footer>
</body></html>"""

def build(evidence, output):
    require(not output.exists(), "Output must not exist")
    evidence = evidence.resolve()
    summary = {}
    for variant in DESIGNS:
        summary[variant] = {m:verify_report(evidence / f"showcase-{variant}-{m}",variant,m) for m in ("5","6")}
        for name, digest in zip(IMAGES,EVIDENCE["screenshots"][variant]):
            source = evidence / f"showcase-{variant}-6/showcase-browser" / name
            require(hashlib.sha256(source.read_bytes()).hexdigest() == digest, "Screenshot hash mismatch")
    output.mkdir(parents=True)
    (output / "tr").mkdir()
    shutil.copyfile(ROOT / "style.css", output / "style.css")
    shutil.copyfile(ROOT.parent / "LICENSE", output / "LICENSE")
    for variant in DESIGNS:
        target = output / "images" / variant
        target.mkdir(parents=True)
        for old,new in zip(IMAGES,NAMES):
            shutil.copyfile(evidence / f"showcase-{variant}-6/showcase-browser" / old,target / new)
    (output / "evidence-summary.json").write_text(json.dumps({"source":EVIDENCE["revision"],
        "run":EVIDENCE["run"],"reports":summary},indent=2)+"\n")
    for lang in ("en","tr"):
        tr = lang == "tr"
        prefix = "../" if tr else ""
        folder = output / "tr" if tr else output
        def write(slug,title,body):
            (folder / slug).write_text(page(lang,slug,title,body),encoding="utf-8")
        cards = []
        for index,(variant,(brand,en,tt,desc_en,desc_tr)) in enumerate(DESIGNS.items(),1):
            label, desc = (tt,desc_tr) if tr else (en,desc_en)
            image = f"{prefix}images/{variant}/home-desktop.png"
            cards.append(f'<article class="design"><a href="{variant}.html"><img loading="lazy" src="{image}" width="1440" height="900" alt="{escape(brand)} — {"gerçek masaüstü görünümü" if tr else "actual desktop render"}"></a><div class="design-copy"><p class="eyebrow">0{index} / {label}</p><h3><a href="{variant}.html">{brand}</a></h3><p>{desc}</p><a href="{variant}.html">{"Tasarımı ve kanıtları incele" if tr else "Explore design and evidence"} →</a></div></article>')
            figs=[]
            for name in NAMES:
                mobile = "mobile" in name
                article = "article" in name
                caption = (("Makale" if article else "Ana sayfa") + (" · Mobil / 375 px" if mobile else " · Masaüstü / 1440 px")) if tr else (("Article" if article else "Homepage") + (" · Mobile / 375 px" if mobile else " · Desktop / 1440 px"))
                src = f"{prefix}images/{variant}/{name}"
                figs.append(f'<figure class="{"mobile" if mobile else "desktop"}"><a href="{src}"><img loading="lazy" src="{src}" alt="{escape(brand+" — "+caption)}"></a><figcaption>{caption}</figcaption></figure>')
            limitations = "Görseller Joomla 6.2.2 test ortamından alınmıştır. İngilizce kurgusal içerik, canlı demo değildir. Bağımsız görsel inceleme, RTL ve yaşam döngüsü testleri bekliyor." if tr else "Screenshots are from the Joomla 6.2.2 test fixture. Synthetic English content, not a live demo. Independent visual review, RTL and lifecycle tests remain pending."
            write(variant+".html",brand,f'<a href="index.html">← {"Tüm tasarımlar" if tr else "All designs"}</a><h1>{brand}<span class="sub">{label}</span></h1><p class="lead">{desc}</p><p>{limitations}</p><div class="actions"><a href="{SOURCE}/examples/templates/joomcraft-{variant}">{"Şablon kaynak kodu" if tr else "Template source"}</a><a href="{RUN}">CI</a></div><div class="screens">{"".join(figs)}</div><p><a href="evidence.html">{"Tam test kapsamı" if tr else "Full test scope"}</a></p>')
        intro = "Yapay zekâ ile sürdürülebilir, özgün ve Joomla mimarisine uygun siteler geliştirmek için açık kaynaklı bir girişim." if tr else "An open-source initiative for building distinctive, maintainable Joomla websites and extensions with AI coding agents."
        gallery = "Üç özgün tasarım" if tr else "Three original directions"
        note = "Gerçek CI ekran görüntüleri. Statik önizleme; canlı Joomla demosu veya yayımlanmış ürün değildir." if tr else "Real CI screenshots. Static previews, not live Joomla demos or published products."
        write("index.html","JoomCraft",f'<section class="hero"><h1>Build Joomla.<br><em>Not AI Slop.</em></h1><p class="lead">{intro}</p><div class="actions"><a class="primary" href="#gallery">{"Tasarım kütüphanesi" if tr else "Explore the design library"}</a><a href="start.html">{"Başlangıç" if tr else "Get started"}</a></div></section><section id="gallery"><p class="eyebrow">01 — 03</p><h2>{gallery}</h2><p>{note}</p><div class="gallery">{"".join(cards)}</div></section>')
        skill_desc = "Yedi taslak beceri: standart biçim doğrulandı; tüm istemcilerde gerçek çalıştırma doğrulanmadı." if tr else "Seven draft skills: reference format validation passed; full native execution across clients remains unverified."
        skill_names = ("core","design","template","critic","component","module","plugin")
        write("skills.html","Beceriler" if tr else "Skills",f'<h1>{"Beceriler" if tr else "Skills"}</h1><p class="lead">{skill_desc}</p><ul class="linklist">'+''.join(f'<li><a href="{SOURCE}/skills/joomla-{n}">joomla-{n}</a></li>' for n in skill_names)+'</ul>')
        start_desc = "İncelenmiş kaynak kodunu geçici bir proje klasöründe kullan. Henüz alpha sürümü yayımlanmadı. Python 3.9+ gerekir." if tr else "Use a reviewed source checkout in a disposable project directory. No alpha release has been published. Python 3.9+ is required."
        start_more = "Şablon ZIP'i yalnızca şablonu kurar; örnek içerikler JoomLab test ortamına ayrıdır. Canlı sitede deneme yapma." if tr else "A template ZIP installs only the template; sample content belongs to the separate JoomLab fixture. Do not test on a live site."
        write("start.html","Başlangıç" if tr else "Get started",f'<h1>{"Başlangıç" if tr else "Get started"}</h1><p class="lead">{start_desc}</p><h2>{"Becerileri önizle" if tr else "Preview skill installation"}</h2><pre><code>python3 scripts/install.py install --agent codex --project /path/to/project --dry-run</code></pre><p><a href="{SOURCE}/scripts/README.md">{"Kurulum ve kaldırma kılavuzu" if tr else "Installation and removal guide"}</a></p><h2>{"Şablon paketi oluştur" if tr else "Build a template package"}</h2><pre><code>python3 examples/templates/build.py --template editorial --output /tmp/joomcraft-editorial.zip</code></pre><p>{start_more}</p><p><a href="{SOURCE}/examples/templates/README.md">{"Şablon belgeleri" if tr else "Template documentation"}</a></p>')
        write("docs.html","Belgeler" if tr else "Documentation",f'<h1>{"Belgeler" if tr else "Documentation"}</h1><ul class="linklist">'+''.join(f'<li><a href="{SOURCE}/{path}">{title}</a></li>' for path,title in [("MANIFESTO.md","Manifesto"),("ARCHITECTURE.md","Architecture"),("ROADMAP.md","Roadmap"),("docker/README.md","JoomLab"),("packages/joomlint","JoomLint"),("docs/release/alpha-completion-plan.md","Alpha scope"),("SECURITY.md","Security")])+'</ul>')
        rows = ''.join(f'<tr><th scope="row">{escape(DESIGNS[v][0])}</th><td>{summary[v][m]["joomla"]}</td><td>{summary[v][m]["php"]}</td><td>56/56</td><td>6/6</td><td><a href="{RUN}/artifacts/{EVIDENCE["artifacts"][v][m]}">{"Rapor" if tr else "Report"}</a></td></tr>' for v in DESIGNS for m in ("5","6"))
        scope = "Bu sonuçlar sadece test edilen kombinasyonlara aittir: Linux/amd64, MariaDB 11.4.14, Chromium 159.0.8154.6. WCAG uygunluk belgesi veya güvenlik garantisi değildir. Kalan güvenlik bulguları, bağımsız görsel inceleme, tam klavye/zoom, kategori/sayfalama, RTL, yaşam döngüsü ve yayın onayı açık." if tr else "Results apply only to the tested combinations: Linux/amd64, MariaDB 11.4.14, Chromium 159.0.8154.6. Not a WCAG certificate or security guarantee. Security findings, independent visual review, full keyboard/zoom, category/pagination, RTL, lifecycle and publication approval remain open."
        write("evidence.html","Kanıtlar" if tr else "Evidence",f'<h1>{"Test kanıtları" if tr else "Test evidence"}</h1><p>{scope}</p><p><a href="{RUN}">CI {EVIDENCE["run"]}</a> · <a href="{REPO}/commit/{EVIDENCE["revision"]}">Source {EVIDENCE["revision"][:7]}</a></p><div class="table-scroll" tabindex="0" role="region" aria-label="{"Test matrisi" if tr else "Test matrix"}"><table><thead><tr><th scope="col">Template</th><th scope="col">Joomla</th><th scope="col">PHP</th><th scope="col">{"Ana sayfa" if tr else "Homepage"}</th><th scope="col">{"Makaleler" if tr else "Articles"}</th><th scope="col">CI</th></tr></thead><tbody>{rows}</tbody></table></div><p><a href="{prefix}evidence-summary.json">JSON</a> · <a href="{SOURCE}/docs/release/security-alpha-audit.md">{"Güvenlik denetimi" if tr else "Security audit"}</a></p>')
    validate_links(output)
    print("Built and checked bilingual review-only gallery; no deployment.")

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.paths=[]
    def handle_starttag(self, tag, attrs):
        for k,v in attrs:
            if k in ("src","href") and v:
                self.paths.append(v)

def validate_links(root):
    for page in sorted(root.rglob("*.html")):
        parser=Links()
        parser.feed(page.read_text(encoding="utf-8"))
        for link in parser.paths:
            p=urlsplit(link)
            if p.scheme or not p.path:
                continue
            target=(page.parent / p.path).resolve()
            require(target.is_relative_to(root.resolve()) and target.is_file(),
                    f"Broken local link: {page.name} -> {link}")

if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--evidence",type=Path,required=True)
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    build(args.evidence,args.out)
