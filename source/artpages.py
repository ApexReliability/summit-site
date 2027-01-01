# -*- coding: utf-8 -*-
"""Article pages and the article library, in French and English, with the same header, hero band, contact band and
footer as the module pages. An article is a reading column with a contents list and Article + FAQPage structured data;
the library lists every article, newest first, with topic filters and a search field once there are enough of them.

Build:   python3 artpages.py OUT
Output:
  OUT/www/articles/, OUT/www/en/articles/                  the library
  OUT/www/articles/<slug>/, OUT/www/en/articles/<slug>/    the articles
  OUT/www/fonts/                                           self-hosted fonts, as on the live site
  OUT/articles-preview.html                                one-file preview, Google Fonts, no analytics

articles.py lists the articles (date, topic); each one's text lives in arts/a_<key>.py. build.py --with-modules puts
them online and in the sitemap.
"""
import os, sys, re, json, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import CSS, MARK_H, COPY_JS, FOCUS_JS, MENU_JS, FONTS, FAV, ANALYTICS, menus, self_fonts, site_page, T, E
from content import FR as HOME_FR, EN as HOME_EN
from modpages import REG, ORDER, MP_CSS
import articles
from articles import ARTS, TOPICS, load, day, minutes, listing

SITE = 'https://summit-reliability.fr/'
UI = {
 'fr': dict(home="Accueil", crumb="Fil d'Ariane", read=lambda n: f"{n} min de lecture",
            toc_label="Sommaire de l'article", box_tag="Summit RMS",
            lib_title="Articles fiabilité et maintenance · Summit RMS",
            lib_desc="Tous les articles de Summit RMS : AMDEC maintenance, criticité, MTBF et stocks de pièces de rechange, avec des méthodes pas à pas et des exemples.",
            lib_h1="Des méthodes de fiabilité à\u00a0appliquer sur vos données",
            lib_lead="AMDEC maintenance, criticité, MTBF, stocks de pièces : chaque article explique une méthode pas à pas, avec un exemple.",
            lib_list="Tous les articles", topics="Filtrer par sujet", every="Tous", search="Rechercher un article",
            count=lambda n: f"{n} article{'s' if n > 1 else ''}", one="article", many="articles",
            none="Aucun article ne correspond.", reset="Tout afficher"),
 'en': dict(home="Home", crumb="Breadcrumb", read=lambda n: f"{n} min read",
            toc_label="Article contents", box_tag="Summit RMS",
            lib_title="Reliability and maintenance articles · Summit RMS",
            lib_desc="All Summit RMS articles: maintenance FMECA, criticality, MTBF and spare parts stock, with step-by-step methods and examples.",
            lib_h1="Reliability methods to apply to your own data",
            lib_lead="Maintenance FMECA, criticality, MTBF, spare parts stock: each article explains one method step by step, with an example.",
            lib_list="All articles", topics="Filter by topic", every="All", search="Search articles",
            count=lambda n: f"{n} article{'s' if n != 1 else ''}", one="article", many="articles",
            none="No article matches.", reset="Show all"),
}

AR_CSS = r"""
/* ---------- article pages: hero band without mock, then a reading column with a sticky contents list ---------- */
.ar-hero{max-width:52rem;padding-block:40px 72px}
.ar-hero h1{font-size:clamp(1.95rem,3.6vw,2.9rem);margin-top:14px}
.ar-hero .eyebrow{margin-top:22px}
.ar-meta{margin-top:22px;font-family:var(--mono);font-size:13px;color:var(--on-hero-2)}
.ar-main{padding-block:64px 88px}
.ar-grid{display:grid;grid-template-columns:230px minmax(0,46rem);gap:64px;align-items:start;justify-content:center}
.ar-toc{position:sticky;top:96px;font-size:14.5px}
.ar-toc summary{list-style:none;font-family:var(--mono);font-size:12.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--fg2);padding-bottom:10px;pointer-events:none}
.ar-toc summary::-webkit-details-marker{display:none}
.ar-toc ol{list-style:none;margin:0;padding:0;border-left:1px solid var(--line)}
.ar-toc a{display:block;padding:7px 0 7px 14px;margin-left:-1px;border-left:2px solid transparent;color:var(--muted);text-decoration:none;line-height:1.4}
.ar-toc a:hover{color:var(--fg);border-left-color:var(--mist)}
.ar-toc a[aria-current="true"]{color:var(--fg);border-left-color:var(--gold);font-weight:600}
.ar-body{font-size:17.5px;line-height:1.7;min-width:0}
.ar-body h2{font-size:clamp(1.4rem,2.3vw,1.8rem);margin-top:56px;scroll-margin-top:88px}
.ar-body > h2:first-child{margin-top:0}
.ar-body p{margin-top:16px}
.ar-body a:not(.btn){color:var(--fg2);text-underline-offset:3px}
.ar-body a:not(.btn):hover{color:var(--fg)}
.ar-body strong{font-weight:600}
.ar-formula{margin:22px 0 6px;padding:16px 20px;border-left:3px solid var(--gold);background:var(--raised);border-radius:0 10px 10px 0;font-family:var(--mono);font-size:16px;color:var(--fg);overflow-wrap:anywhere}
.ar-code{margin:18px 0 6px;padding:14px 18px;border:1px solid var(--line);background:var(--surface);border-radius:10px;font-family:var(--mono);font-size:15px;overflow-x:auto}
.ar-code code{font-family:inherit}
.ar-fig{margin:24px 0 8px;overflow-x:auto}
.ar-fig table{width:100%;border-collapse:collapse;background:var(--surface);border:1px solid var(--line);border-radius:12px;overflow:hidden;font-size:15.5px;line-height:1.45}
.ar-fig th,.ar-fig td{padding:12px 16px;text-align:left;border-top:1px solid var(--line);vertical-align:top}
.ar-fig thead th{border-top:0;background:var(--raised);font-weight:600;color:var(--fg)}
.ar-fig td{color:var(--muted)}
.ar-fig td:first-child{color:var(--fg);font-weight:600}
.ar-fig .n{text-align:right;white-space:nowrap}
.ar-fig td.n{font-family:var(--mono);font-variant-numeric:tabular-nums;color:var(--fg)}
.ar-fig table.narrow{width:auto;min-width:min(100%,30rem)}
.ar-fig figcaption{margin-top:10px;font-size:14px;color:var(--muted);line-height:1.5}
.ar-list{list-style:none;margin:18px 0 0;padding:0;display:flex;flex-direction:column;gap:14px}
.ar-list li{position:relative;padding-left:24px}
.ar-list li::before{content:"";position:absolute;left:0;top:.62em;width:10px;height:10px;border-radius:2px;background:var(--gold)}
.ar-box{margin-top:56px;padding:28px 30px;background:var(--surface);border:1px solid var(--line);border-radius:14px;box-shadow:var(--mock-shadow)}
.ar-box .tag{font-family:var(--mono);font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--fg2)}
.ar-box h2{margin-top:10px;scroll-margin-top:88px}
.ar-box p{color:var(--muted);font-size:16.5px}
.ar-box .btn{margin-top:22px}
.ar-faq{margin-top:56px}
.ar-faq h2{margin-bottom:18px}
@media (max-width:980px){
  .ar-grid{grid-template-columns:minmax(0,1fr);gap:28px}
  .ar-toc{position:static;border:1px solid var(--line);border-radius:12px;background:var(--surface);padding:14px 18px}
  .ar-toc summary{pointer-events:auto;cursor:pointer;padding-bottom:0;display:flex;justify-content:space-between;align-items:center}
  .ar-toc summary::after{content:"";width:9px;height:9px;border-right:2px solid var(--fg2);border-bottom:2px solid var(--fg2);transform:translateY(-3px) rotate(45deg);transition:transform .2s ease}
  .ar-toc[open] summary::after{transform:translateY(2px) rotate(-135deg)}
  .ar-toc[open] ol{margin-top:12px}
}
@media (max-width:640px){
  .ar-hero{padding-block:24px 52px}
  .ar-main{padding-block:36px 64px}
  .ar-body{font-size:17px}
  .ar-box{padding:22px 20px}
  .ar-fig table{font-size:14.5px}
  .ar-fig th,.ar-fig td{padding:10px 9px}
  .ar-formula{font-size:15px;padding:14px 16px}
}
"""

LB_CSS = r"""
/* ---------- article library ---------- */
.lb-hero{padding-block:40px 60px}
.lb-hero h1{margin-top:22px}
.lb{padding-block:56px 88px}
.lb-h{display:flex;align-items:baseline;justify-content:space-between;gap:16px;flex-wrap:wrap}
.lb-h h2{font-size:clamp(1.4rem,2.3vw,1.8rem)}
.lb-c{color:var(--muted);font-size:15.5px;font-variant-numeric:tabular-nums}
.lb-tools{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:14px 24px;margin-top:20px}
.lb-tools[hidden]{display:none}
.lb-f{display:flex;flex-wrap:wrap;gap:8px}
.lb-f button{min-height:44px;padding:8px 16px;border:1px solid var(--line);border-radius:999px;background:transparent;color:var(--fg);font:500 15px/1.2 var(--sans);cursor:pointer}
.lb-f button span{margin-left:4px;color:var(--muted);font-variant-numeric:tabular-nums}
.lb-f button:hover{border-color:var(--fg2)}
.lb-f button[aria-pressed="true"]{background:var(--action);border-color:var(--action);color:var(--on-action)}
.lb-f button[aria-pressed="true"] span{color:inherit}
.lb-q{flex:0 1 250px;min-height:44px;padding:8px 16px;border:1px solid var(--line);border-radius:8px;background:var(--surface);color:var(--fg);font:400 16px/1.3 var(--sans)}
.lb-q::placeholder{color:var(--muted);opacity:1}
.lb-l{list-style:none;margin:28px 0 0;padding:0;border-bottom:1px solid var(--line)}
.lb-i{position:relative;display:grid;grid-template-columns:220px minmax(0,1fr);gap:8px 48px;padding:28px 0;border-top:1px solid var(--line)}
.lb-i[hidden]{display:none}
.lb-m{display:flex;flex-direction:column;gap:4px;font-size:14.5px;color:var(--muted)}
.lb-t{font-weight:600;color:var(--fg2);font-size:15.5px}
.lb-i h3{font-size:clamp(1.15rem,1.9vw,1.4rem);line-height:1.25;max-width:40rem}
.lb-i h3 a{text-decoration:none}
.lb-i h3 a::after{content:"";position:absolute;inset:0}
.lb-i:hover h3 a{text-decoration:underline;text-decoration-color:var(--gold);text-decoration-thickness:2px;text-underline-offset:5px}
.lb-i h3 a:focus-visible{outline:none}
.lb-i:focus-within{outline:3px solid var(--gold);outline-offset:3px;border-radius:4px}
.lb-i p{margin-top:8px;max-width:44rem;color:var(--muted);font-size:16.5px}
.lb-0{margin-top:28px;color:var(--muted)}
.lb-0 button{padding:10px 4px;border:0;background:none;color:var(--fg);font:600 16px/1.3 var(--sans);text-decoration:underline;text-underline-offset:3px;cursor:pointer}
@media (max-width:760px){
  .lb{padding-block:36px 64px}
  .lb-hero{padding-block:24px 44px}
  .lb-i{grid-template-columns:minmax(0,1fr);padding:22px 0}
  .lb-m{flex-direction:row;flex-wrap:wrap;gap:2px 12px;align-items:baseline}
  .lb-q{flex:1 1 100%}
}
"""

# topic buttons and search field; the words of a search match in any order, accents and case ignored
LB_JS = r"""
(function(){
  var box=document.querySelector('.lb-tools');if(!box)return;
  box.hidden=false;
  var items=[].slice.call(document.querySelectorAll('.lb-i')),btns=[].slice.call(box.querySelectorAll('[data-topic]')),
      q=box.querySelector('.lb-q'),count=document.querySelector('.lb-c'),none=document.querySelector('.lb-0'),topic='';
  function flat(s){return s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase()}
  var text=items.map(function(x){return flat(x.textContent)});
  function show(){
    var w=q?flat(q.value).split(/\s+/).filter(Boolean):[],n=0;
    items.forEach(function(x,k){var on=(!topic||x.getAttribute('data-topic')===topic)&&w.every(function(a){return text[k].indexOf(a)>=0});x.hidden=!on;if(on)n++});
    btns.forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-topic')===topic?'true':'false')});
    count.textContent=n+' '+count.getAttribute(n===1||(!n&&document.documentElement.lang==='fr')?'data-one':'data-many');
    none.hidden=n>0;
  }
  btns.forEach(function(b){b.addEventListener('click',function(){topic=b.getAttribute('data-topic');show()})});
  if(q)q.addEventListener('input',show);
  none.querySelector('button').addEventListener('click',function(){topic='';if(q)q.value='';show();(q||btns[0]).focus()});
  show();
})();
"""

# the contents list follows the reading position; on phones it opens on demand (closed by default below 980px)
AR_JS = r"""
(function(){
  var wide=matchMedia('(min-width: 981px)');
  [].forEach.call(document.querySelectorAll('.ar-toc'),function(toc){
    if(wide.matches)toc.open=true;
    var links=[].slice.call(toc.querySelectorAll('a')),heads=links.map(function(a){return document.getElementById(a.getAttribute('href').slice(1))});
    function on(){if(!toc.offsetParent)return;var y=innerHeight*.3,k=0;heads.forEach(function(h,i){if(h&&h.getBoundingClientRect().top<y)k=i});
      links.forEach(function(a,i){a.setAttribute('aria-current',i===k?'true':'false')})}
    addEventListener('scroll',on,{passive:true});on();
    links.forEach(function(a){a.addEventListener('click',function(){if(!wide.matches)toc.open=false})});
  });
})();
"""


def inline(s, lang, lk):
    """Escape and set French typography, then **bold** and [label](module key | https URL)."""
    s = T({'lang': lang}, s)
    if lang == 'fr':
        s = s.replace(' %', '&nbsp;%').replace('\u00a0', '&nbsp;')
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    def link(m):
        label, target = m.group(1), m.group(2)
        href = target if target.startswith('http') else lk['mod'](target)
        return f'<a href="{href}">{label}</a>'
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', link, s)


def links(key, lang, preview):
    """Relative links of an article page, or of the library when key is None."""
    root = ('../' if key is None else '../../') + ('' if lang == 'fr' else '../')
    home = root if lang == 'fr' else root + 'en/'
    other = 'en' if lang == 'fr' else 'fr'
    if preview:
        return dict(home='#', mod=lambda k: '#', lib='#', other='#', fonts=None)
    return dict(home=home, lib=home + 'articles/', fonts=root + 'fonts/',
                mod=lambda k: root + ('modules/' if lang == 'fr' else 'en/modules/') + REG[k]['slug'][lang] + '/',
                other=root + ('en/articles/' if other == 'en' else 'articles/') + ('' if key is None else getattr(load(key), other.upper())['slug'] + '/'))


def header(key, lang, lk, t, i, preview):
    U = UI[lang]; H = HOME_FR if lang == 'fr' else HOME_EN
    home = lk['home']; hm = ' data-go="home"' if preview else ''
    other = 'en' if lang == 'fr' else 'fr'
    sw = f'<a class="lang" href="{lk["other"]}" hreflang="{other}" lang="{other}" title="{E(H["switch_title"])}">{H["switch_label"]}</a>'
    items = [(REG[k]['num'], REG[k]['name'][lang], H['mods_blurb'][n], lk['mod'](k), '') for n, k in enumerate(ORDER)]
    dd, art_dd, mob = menus(t, H, items, (f'{home}#fonctionnalites', hm),
                            [(f'{home}#concept', H['nav'][0], hm), (f'{home}#offre', H['nav'][2], hm)], i,
                            articles.for_menu(lang, home, cur=key or 'all', preview=preview))
    nav = f'<a href="{home}#concept"{hm}>{t(H["nav"][0])}</a>{dd}<a href="{home}#offre"{hm}>{t(H["nav"][2])}</a>{art_dd}'
    return f'''<header class="bar"><div class="wrap top"><a class="brand" href="{home}"{hm} aria-label="Summit RMS, {E(U["home"])}">{MARK_H}<b>Summit</b><span>RMS</span></a>
<nav class="nav"><span class="links">{nav}</span><a class="btn btn-gold" href="#{i("contact")}"><span class="l">{t(H["nav_cta"])}</span><span class="s">{t(H["nav_cta_short"])}</span></a>{sw}{mob}</nav></div></header>'''


def closing(lang, t, i, h2, p):
    """Contact band and footer."""
    H = HOME_FR if lang == 'fr' else HOME_EN
    return f'''<section class="contact" id="{i("contact")}" style="padding-block:0"><div class="wrap">
<div><div class="eyebrow">{t(H["k_eyebrow"])}</div><h2>{h2}</h2><p>{p}</p></div>
<div class="mail"><span>{t(H["k_label"])}</span><a class="addr" href="mailto:{H["email"]}">{H["email"]}</a>
<div class="row"><button class="btn btn-gold copy" type="button" data-email="{H["email"]}" data-done="{E(H["copied"])}">{t(H["copy"])}</button></div></div>
</div></section>
</main>
<footer><div class="wrap"><span>{t(H["foot"])}</span><span>© 2026 Apex Reliability · {t(H["nocookie"])}</span></div></footer>'''


def markup(key, lang, preview=False, p=''):
    A = load(key); L = getattr(A, lang.upper()); U = UI[lang]; R = ARTS[key]
    t = lambda s: T({'lang': lang}, s).replace('"', '&quot;')
    lk = links(key, lang, preview)
    home, mod = lk['home'], lk['mod']
    x = lambda s: inline(s, lang, lk)
    i = lambda n: p + n
    go = lambda k: f' data-go="{k}"' if preview else ''

    out, toc = [], []
    for b in L['body']:
        kind = b[0]
        if kind == 'h2':
            toc.append((b[1], b[2])); out.append(f'<h2 id="{i(b[1])}">{x(b[2])}</h2>')
        elif kind == 'p':
            out.append(f'<p>{x(b[1])}</p>')
        elif kind == 'formula':
            out.append(f'<p class="ar-formula">{x(b[1])}</p>')
        elif kind == 'code':
            out.append(f'<pre class="ar-code"><code>{E(b[1])}</code></pre>')
        elif kind == 'table':
            head, rows, cap, num = b[1], b[2], b[3], b[4]
            cls = lambda c: ' class="n"' if c in num else ''
            th = ''.join(f'<th scope="col"{cls(c)}>{x(h)}</th>' for c, h in enumerate(head))
            tr = ''.join('<tr>' + ''.join(f'<td{cls(c)}>{x(v)}</td>' for c, v in enumerate(r)) + '</tr>' for r in rows)
            tcls = ' class="narrow"' if len(head) <= 2 else ''
            out.append(f'<figure class="ar-fig"><table{tcls}><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table><figcaption>{x(cap)}</figcaption></figure>')
        elif kind == 'ul':
            out.append('<ul class="ar-list">' + ''.join(f'<li>{x(s)}</li>' for s in b[1]) + '</ul>')
        elif kind == 'box':
            _, bid, title, paras, (label, target) = b
            toc.append((bid, title))
            ps = ''.join(f'<p>{x(s)}</p>' for s in paras)
            out.append(f'<aside class="ar-box" aria-labelledby="{i(bid)}"><span class="tag">{U["box_tag"]}</span><h2 id="{i(bid)}">{x(title)}</h2>{ps}'
                       f'<a class="btn btn-action" href="{mod(target)}">{t(label)} →</a></aside>')
    toc.append(('faq', L['faq_h2']))
    faq = ''.join(f'<details><summary>{x(q)}</summary><p>{x(a)}</p></details>' for q, a in L['faq'])
    tocl = ''.join(f'<li><a href="#{i(a)}">{x(b)}</a></li>' for a, b in toc)
    meta = f'<time datetime="{R["date"]}">{E(day(R["date"], lang))}</time> · {E(U["read"](minutes(L)))}'

    return f'''{header(key, lang, lk, t, i, preview)}
<div class="hero mp">
<div class="wrap"><div class="ar-hero">
<nav class="mp-crumb rv" aria-label="{E(U["crumb"])}"><a href="{home}"{go("home")}>{t(U["home"])}</a><span class="sep" aria-hidden="true">/</span><a href="{lk["lib"]}"{go("library")}>Articles</a><span class="sep" aria-hidden="true">/</span><span aria-current="page">{t(R["short"][lang])}</span></nav>
<div class="eyebrow rv" style="--d:120ms">{t(L["eyebrow"])}</div>
<h1 class="rv" style="--d:220ms">{x(L["h1"])}</h1>
<p class="lead rv" style="--d:420ms">{x(L["lead"])}</p>
<p class="ar-meta rv" style="--d:520ms">{meta}</p>
</div></div></div>
<main>
<section class="ar-main"><div class="wrap ar-grid">
<details class="ar-toc"><summary>{t(L["toc"])}</summary><nav aria-label="{E(U["toc_label"])}"><ol>{tocl}</ol></nav></details>
<article class="ar-body">
{"".join(out)}
<div class="ar-faq mp-faq"><h2 id="{i("faq")}">{x(L["faq_h2"])}</h2>{faq}</div>
</article>
</div></section>
{closing(lang, t, i, x(L["cta_h2"]), x(L["cta_p"]))}'''


def library_markup(lang, preview=False, p=''):
    U = UI[lang]; H = HOME_FR if lang == 'fr' else HOME_EN
    t = lambda s: T({'lang': lang}, s).replace('"', '&quot;')
    lk = links(None, lang, preview)
    i = lambda n: p + n
    hm = ' data-go="home"' if preview else ''
    arts = listing(lang)
    row = lambda a: (f'<li class="lb-i" data-topic="{a["topic"]}"><div class="lb-m"><span class="lb-t">{t(TOPICS[a["topic"]][lang])}</span>'
                     f'<time datetime="{a["date"]}">{E(day(a["date"], lang))}</time><span>{E(U["read"](a["mins"]))}</span></div>'
                     f'<div><h3><a href="{"#" if preview else a["slug"] + "/"}"' + (f' data-go="{a["key"] or "sample"}"' if preview else '') +
                     f'>{t(a["title"])}</a></h3><p>{t(a["desc"])}</p></div></li>')
    used = [k for k in TOPICS if any(a['topic'] == k for a in arts)]
    tools = ''
    if len(used) > 1:
        n = lambda k: sum(a['topic'] == k for a in arts)
        pills = (f'<button type="button" data-topic="" aria-pressed="true">{t(U["every"])} <span>{len(arts)}</span></button>' +
                 ''.join(f'<button type="button" data-topic="{k}" aria-pressed="false">{t(TOPICS[k][lang])} <span>{n(k)}</span></button>' for k in used))
        tools += f'<div class="lb-f" role="group" aria-label="{E(U["topics"])}">{pills}</div>'
    if len(arts) >= articles.SEARCH_FROM:
        tools += f'<input class="lb-q" id="{i("q")}" type="search" placeholder="{E(U["search"])}" aria-label="{E(U["search"])}" autocomplete="off">'
    if tools:  # shown by LB_JS: without JavaScript the whole list simply stays visible
        tools = f'<div class="lb-tools" hidden>{tools}</div>'
    return f'''{header(None, lang, lk, t, i, preview)}
<div class="hero mp">
<div class="wrap"><div class="ar-hero lb-hero">
<nav class="mp-crumb rv" aria-label="{E(U["crumb"])}"><a href="{lk["home"]}"{hm}>{t(U["home"])}</a><span class="sep" aria-hidden="true">/</span><span aria-current="page">Articles</span></nav>
<h1 class="rv" style="--d:120ms">{t(U["lib_h1"])}</h1>
<p class="lead rv" style="--d:320ms">{t(U["lib_lead"])}</p>
</div></div></div>
<main>
<section class="lb"><div class="wrap">
<div class="lb-h"><h2>{t(U["lib_list"])}</h2><p class="lb-c" role="status" data-one="{U["one"]}" data-many="{U["many"]}">{E(U["count"](len(arts)))}</p></div>
{tools}
<ol class="lb-l">{"".join(row(a) for a in arts)}</ol>
<p class="lb-0" hidden>{t(U["none"])} <button type="button">{t(U["reset"])}</button></p>
</div></section>
{closing(lang, t, i, t(H["k_h2"]), t(H["k_txt"]))}'''


def ld(key, lang):
    A = load(key); L = getattr(A, lang.upper())
    url = SITE + ('articles/' if lang == 'fr' else 'en/articles/') + L['slug'] + '/'
    art = {"@context": "https://schema.org", "@type": "Article", "headline": L['h1'], "description": L['meta_desc'],
           "inLanguage": lang, "mainEntityOfPage": url, "datePublished": ARTS[key]['date'],
           "image": SITE + ('og-fr.png' if lang == 'fr' else 'og-en.png'),
           "author": {"@type": "Organization", "name": "Summit RMS", "url": SITE},
           "publisher": {"@type": "Organization", "name": "Apex Reliability", "url": SITE}}
    faq = {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in L['faq']]}
    dump = lambda o: json.dumps(o, ensure_ascii=False).replace('</', '<\\/')
    return f'<script type="application/ld+json">{dump(art)}</script>\n<script type="application/ld+json">{dump(faq)}</script>'


def shell(lang, title, desc, og_title, fr_url, en_url, fonts, css, extra, content, js, og_type='website'):
    self_url = fr_url if lang == 'fr' else en_url
    og = SITE + ('og-fr.png' if lang == 'fr' else 'og-en.png')
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{self_url}">
<link rel="alternate" hreflang="fr" href="{fr_url}">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="alternate" hreflang="x-default" href="{fr_url}">
<meta property="og:title" content="{E(og_title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{self_url}">
<meta property="og:type" content="{og_type}">
<meta property="og:image" content="{og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#EAF2F4" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#0B2730" media="(prefers-color-scheme: dark)">
<link rel="icon" href="{FAV}">
{fonts}
<style>{css}</style>
{extra}
</head>
<body>
{content}
<script>{js}</script>
</body>
</html>
'''


def page(key, lang, preview=False, analytics=False):
    L = getattr(load(key), lang.upper())
    fonts = FONTS if preview else self_fonts(links(key, lang, False)['fonts'])
    extra = (f'<meta property="article:published_time" content="{ARTS[key]["date"]}">\n' + ld(key, lang) +
             ('\n' + ANALYTICS if analytics and not preview else ''))
    return shell(lang, L['meta_title'], L['meta_desc'], L['h1'], SITE + 'articles/' + load(key).FR['slug'] + '/',
                 SITE + 'en/articles/' + load(key).EN['slug'] + '/', fonts, CSS + MP_CSS + AR_CSS, extra,
                 markup(key, lang, preview), COPY_JS + MENU_JS + AR_JS + (PV_IN if preview else ''), 'article')


def library_page(lang, preview=False, analytics=False):
    U = UI[lang]
    base = SITE + ('articles/' if lang == 'fr' else 'en/articles/')
    data = {"@context": "https://schema.org", "@type": "CollectionPage", "name": U['lib_title'], "description": U['lib_desc'],
            "url": base, "inLanguage": lang, "publisher": {"@type": "Organization", "name": "Apex Reliability", "url": SITE},
            "hasPart": [{"@type": "Article", "headline": a['title'], "url": base + a['slug'] + '/', "datePublished": a['date']} for a in listing(lang) if a['key']]}
    extra = (f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>' +
             ('\n' + ANALYTICS if analytics and not preview else ''))
    fonts = FONTS if preview else self_fonts(links(None, lang, False)['fonts'])
    return shell(lang, U['lib_title'], U['lib_desc'], U['lib_title'], SITE + 'articles/', SITE + 'en/articles/', fonts,
                 CSS + MP_CSS + AR_CSS + LB_CSS, extra, library_markup(lang, preview),
                 COPY_JS + MENU_JS + LB_JS + (PV_IN if preview else ''))


# ---------- preview: the real pages in a frame (desktop or phone width), today and with made-up entries ----------
PV_SAMPLES = [
 dict(topic='amdec', date='2027-01-08', mins=7, fr=("Mettre à jour son AMDEC maintenance avec les ordres de travail", "Comment passer d'une AMDEC figée à une AMDEC qui suit les pannes réelles, sans tout recoter."),
      en=("Keeping your maintenance FMECA up to date with work orders", "How to move from a frozen FMECA to one that follows real failures, without rating everything again.")),
 dict(topic='ot', date='2027-01-15', mins=5, fr=("Codes de défaillance dans la GMAO : combien, et lesquels ?", "Construire une liste courte que les techniciens utilisent vraiment, à partir des modes de l'AMDEC."),
      en=("Failure codes in the CMMS: how many, and which ones?", "Build a short list that technicians really use, starting from the FMECA modes.")),
 dict(topic='indicateurs', date='2027-01-22', mins=6, fr=("Calculer le MTBF et le MTTR sans fausser la comparaison", "Le niveau, la période et les arrêts à retenir pour que deux équipements se comparent."),
      en=("Calculating MTBF and MTTR without skewing the comparison", "The level, the period and the stops to keep so that two assets can be compared.")),
 dict(topic='criticite', date='2027-01-29', mins=6, fr=("Matrice de criticité : fixer des seuils qui servent à décider", "Relier chaque zone de la matrice à une action, et non à une couleur."),
      en=("Criticality matrix: setting thresholds that drive decisions", "Tie each zone of the matrix to an action, not just a colour.")),
 dict(topic='pieces', date='2027-02-05', mins=5, fr=("Pièces critiques sans historique : par où commencer", "Estimer un premier stock avec l'AMDEC, puis le corriger dès les premières pannes."),
      en=("Critical parts with no history: where to start", "Estimate a first stock from the FMECA, then correct it from the first failures.")),
 dict(topic='amdec', date='2027-02-12', mins=8, fr=("Mener un atelier AMDEC en une demi-journée", "Qui inviter, quoi préparer et comment garder le groupe sur les modes qui comptent."),
      en=("Running an FMECA workshop in half a day", "Who to invite, what to prepare and how to keep the group on the modes that matter.")),
 dict(topic='criticite', date='2027-02-19', mins=5, fr=("Classer ses équipements par le risque plutôt que par le coût", "Pourquoi le classement change, et ce que cela déplace dans le plan de maintenance."),
      en=("Ranking assets by risk rather than by cost", "Why the ranking changes, and what it moves in the maintenance plan.")),
]

PV_IN = r"""
addEventListener('click',function(e){
  var a=e.target.closest&&e.target.closest('a');if(!a)return;
  e.preventDefault();
  var h=a.getAttribute('href'),g=a.getAttribute('data-go');
  if(a.classList.contains('lang'))parent.postMessage({pv:1,lang:a.getAttribute('hreflang')},'*');
  else if(g)parent.postMessage({pv:1,go:g},'*');
  else if(h.length>1&&h[0]==='#'){var el=document.getElementById(h.slice(1));if(el)el.scrollIntoView()}
});
"""
PV_CSS = """
:root{color-scheme:light dark}
body{margin:0;height:100vh;height:100dvh;display:flex;flex-direction:column;background:light-dark(#E1EBED,#04151A);color:light-dark(#004F60,#E8F1F3);font:500 15px/1.3 'IBM Plex Sans',system-ui,sans-serif}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
.pv{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;padding:8px 12px;border-bottom:1px solid light-dark(#C3D7DB,#24525C)}
.pv div{display:flex;border:1px solid light-dark(#9CC3CA,#24525C);border-radius:8px;overflow:hidden}
.pv button{min-height:40px;padding:6px 13px;border:0;background:transparent;color:inherit;font:inherit;cursor:pointer}
.pv button+button{border-left:1px solid light-dark(#9CC3CA,#24525C)}
.pv button[aria-pressed=true]{background:light-dark(#004F60,#4FB3C1);color:light-dark(#F3F7F8,#071C22)}
.pv button:focus-visible{outline:3px solid #FCC200;outline-offset:-3px}
#note{flex:1 1 100%;margin:0;font-weight:400;font-size:14px}
#note[hidden]{display:none}
#stage{flex:1;min-height:0;display:flex;justify-content:center}
iframe{border:0;width:100%;height:100%;background:light-dark(#F3F7F8,#071C22)}
#stage.phone{padding:14px}
#stage.phone iframe{width:390px;max-width:100%;max-height:844px;border-radius:24px;outline:8px solid #0B1A1F}
@media (max-width:600px){.pv .dev{display:none}.pv button{padding:6px 10px}}
"""


def preview():
    """One file holding the library, the first article and the home page, today and with sample entries."""
    pages = {}
    first = next(iter(ARTS))
    for when in ('now', 'later'):
        articles.SAMPLES[:] = PV_SAMPLES if when == 'later' else []
        for lg in ('fr', 'en'):
            H = HOME_FR if lg == 'fr' else HOME_EN
            home = site_page(H, '#', SITE, SITE, 'en' if lg == 'fr' else 'fr', mod_links=['#'] * 5, arts=articles.for_menu(lg, '', preview=True))
            pages[f'library-{lg}-{when}'] = library_page(lg, True)
            pages[f'{first}-{lg}-{when}'] = page(first, lg, True)
            pages[f'home-{lg}-{when}'] = home.replace('</body>', f'<script>{PV_IN}</script></body>')
    articles.SAMPLES[:] = []
    grp = lambda a, opts, cls='': f'<div role="group"{cls}>' + ''.join(f'<button type="button" data-k="{a}" data-v="{v}">{l}</button>' for v, l in opts) + '</div>'
    data = json.dumps(pages, ensure_ascii=False).replace('</', '<\\/').replace('<!--', '<\\!--')
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Articles menu and library preview</title>
<meta name="claude:search" content="Review preview of a website change for Summit RMS: an Articles menu in the top bar and a library page listing every article, with topic filters and search. A toolbar switches page, language, phone width, theme, and between today's single article and a fuller library with sample titles.">
{FONTS}
<style>{PV_CSS}</style></head>
<body>
<div class="pv">
{grp('go', [('library', 'Library'), (first, 'Article'), ('home', 'Home')])}
{grp('when', [('now', 'Today'), ('later', 'In 7 weeks')])}
{grp('lang', [('fr', 'FR'), ('en', 'EN')])}
{grp('dev', [('desktop', 'Desktop'), ('phone', 'Phone')], ' class="dev"')}
{grp('theme', [('light', 'Light'), ('dark', 'Dark')])}
<p id="note" hidden>Only the article on minimum stock is real. The seven others are sample titles, to show the menu and the filters once they fill up.</p>
</div>
<div id="stage"><iframe id="f" title="Page preview"></iframe></div>
<script>
const PAGES={data};
const st={{go:'library',when:'now',lang:'fr',dev:'desktop',theme:matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light'}},f=document.getElementById('f');
let shown='';
function paint(){{try{{f.contentDocument.documentElement.setAttribute('data-theme',st.theme)}}catch(e){{}}}}
function show(){{
  const id=st.go+'-'+st.lang+'-'+st.when;
  if(id!==shown){{shown=id;f.srcdoc=PAGES[id].replace('<html ','<html data-theme="'+st.theme+'" ')}}else paint();
  document.documentElement.setAttribute('data-theme',st.theme);
  document.getElementById('stage').className=st.dev;
  document.getElementById('note').hidden=st.when!=='later';
  document.querySelectorAll('[data-k]').forEach(b=>b.setAttribute('aria-pressed',String(st[b.dataset.k]===b.dataset.v)));
}}
document.querySelectorAll('[data-k]').forEach(b=>b.addEventListener('click',()=>{{st[b.dataset.k]=b.dataset.v;show()}}));
addEventListener('message',e=>{{if(!e.data||!e.data.pv)return;if(e.data.lang)st.lang=e.data.lang;if(e.data.go&&PAGES[e.data.go+'-fr-now'])st.go=e.data.go;show()}});
show();
</script>
</body></html>
"""


def write_pages(root, analytics=True):
    """The library and every article, as they go online."""
    for lang in ('fr', 'en'):
        base = os.path.join(root, 'articles' if lang == 'fr' else os.path.join('en', 'articles'))
        os.makedirs(base, exist_ok=True)
        open(os.path.join(base, 'index.html'), 'w', encoding='utf-8').write(library_page(lang, analytics=analytics))
        for k in ARTS:
            d = os.path.join(base, getattr(load(k), lang.upper())['slug'])
            os.makedirs(d, exist_ok=True)
            open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(page(k, lang, analytics=analytics))


def sitemap():
    """(French URL, English URL, last change) for the library and every article."""
    urls = [(SITE + 'articles/', SITE + 'en/articles/', max(r['date'] for r in ARTS.values()))]
    return urls + [(f"{SITE}articles/{load(k).FR['slug']}/", f"{SITE}en/articles/{load(k).EN['slug']}/", r['date']) for k, r in ARTS.items()]


if __name__ == '__main__':
    out = sys.argv[1]
    write_pages(os.path.join(out, 'www'), analytics=False)
    shutil.copytree(os.path.join(HERE, 'fonts'), os.path.join(out, 'www', 'fonts'), dirs_exist_ok=True)
    open(os.path.join(out, 'articles-preview.html'), 'w', encoding='utf-8').write(preview())
    print('built', len(ARTS), 'article(s)')
