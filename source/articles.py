# -*- coding: utf-8 -*-
"""Register of the website articles, used by the header menu of every page, the library and the sitemap.

To add an article: write arts/a_<key>.py, then add one line to ARTS. The menus, the library, its filters and the
sitemap follow at the next build.
"""
import re, importlib

LATEST = 3        # articles shown in the header menu
SEARCH_FROM = 6   # the library shows its search field from this many articles; topic filters show from two topics

TOPICS = {
 'amdec':       dict(fr="AMDEC", en="FMECA"),
 'ot':          dict(fr="Ordres de travail", en="Work orders"),
 'pieces':      dict(fr="Pièces de rechange", en="Spare parts"),
 'indicateurs': dict(fr="Indicateurs", en="Indicators"),
 'criticite':   dict(fr="Criticité", en="Criticality"),
}
# key -> publishing date, topic, short name for the breadcrumb. On equal dates the first ones here show first.
ARTS = {
 'amdec': dict(date='2027-01-01', topic='amdec', short=dict(fr="Mettre à jour l'AMDEC", en="Updating the FMECA")),
 'codes': dict(date='2027-01-01', topic='ot', short=dict(fr="Codes de défaillance", en="Failure codes")),
 'mtbf': dict(date='2027-01-01', topic='indicateurs', short=dict(fr="Calcul du MTBF", en="Calculating MTBF")),
 'stock': dict(date='2027-01-01', topic='pieces', short=dict(fr="Stock minimum", en="Minimum stock")),
}

MONTHS = {
 'fr': "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split(),
 'en': "January February March April May June July August September October November December".split(),
}


def load(key):
    return importlib.import_module('arts.a_' + key)


def day(iso, lang):
    y, m, d = (int(x) for x in iso.split('-'))
    return f"{'1er' if d == 1 and lang == 'fr' else d} {MONTHS[lang][m - 1]} {y}"


def words(L):
    parts = [L['h1'], L['lead']]
    for b in L['body']:
        k = b[0]
        if k == 'h2': parts.append(b[2])
        elif k in ('p', 'formula', 'code'): parts.append(b[1])
        elif k == 'table': parts += b[1] + [v for r in b[2] for v in r] + [b[3]]
        elif k == 'ul': parts += b[1]
        elif k == 'box': parts += [b[2]] + b[3]
    parts += [q + ' ' + a for q, a in L['faq']]
    return len(re.findall(r'\w+', ' '.join(parts)))


def minutes(L):
    return max(1, round(words(L) / 200))


def listing(lang):
    """Every article, newest first."""
    out = []
    for k, r in ARTS.items():
        L = getattr(load(k), lang.upper())
        out.append(dict(key=k, slug=L['slug'], title=L['h1'], desc=L['meta_desc'], topic=r['topic'], date=r['date'], mins=minutes(L)))
    return sorted(out, key=lambda a: a['date'], reverse=True)


def for_menu(lang, base, cur=None, preview=False):
    """What the header needs. base: relative path to the folder that holds articles/. cur: 'all' on the library page,
    an article key on its own page."""
    href = lambda slug: '#' if preview else base + 'articles/' + (slug + '/' if slug else '')
    here = lambda k: ' aria-current="page"' if k and k == cur else ''
    go = lambda k: f' data-go="{k}"' if preview else ''
    rows = [(a['title'], f"{TOPICS[a['topic']][lang]} · {day(a['date'], lang)}", href(a['slug']), go(a['key']) + here(a['key']))
            for a in listing(lang)[:LATEST]]
    return dict(rows=rows, all=(href(''), go('library') + here('all')))
