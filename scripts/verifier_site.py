#!/usr/bin/env python3
"""Contrôle du site LCE construit (dist/).

Lancé par .github/workflows/controle.yml après `bun run build`, et utilisable
en local :  python3 scripts/verifier_site.py

Vérifie :
- chaque page HTML de la racine source est présente dans dist/ ;
- balises correctement imbriquées (hors éléments vides) ;
- <title>, meta description, canonical (sauf 404) ;
- un seul <h1> par page, aucune marche de plus d'un niveau entre titres ;
- aucun attribut style="" en ligne ;
- blocs JSON-LD valides ;
- liens et ressources internes existants (href, src) ;
- images dotées d'un alt, target="_blank" accompagné de rel="noopener" ;
- sitemap.xml : XML valide, une URL par page (sauf 404), pas d'URL morte ;
- robots.txt déclare le sitemap, llms.txt présent ;
- 404.html présente, en noindex, avec <base href="/">.

Code de sortie : 0 si tout est conforme, 1 sinon.
"""

from __future__ import annotations

import glob
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(RACINE, "dist")

VIDES = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "source", "track", "wbr",
}

EXTERNES = ("http://", "https://", "mailto:", "tel:", "data:", "javascript:")


class Page(HTMLParser):
    """Parseur HTML minimal : imbrication, titres, attributs, JSON-LD."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pile: list[tuple[str, int]] = []
        self.erreurs: list[str] = []
        self.titres: list[int] = []
        self.hrefs: list[str] = []
        self.srcs: list[str] = []
        self.attributs: list[tuple[str, dict[str, str | None]]] = []
        self.liens_blank: list[dict[str, str | None]] = []
        self.images: list[dict[str, str | None]] = []
        self._dans_ld = False
        self._ld_courant: list[str] = []
        self.ld: list[str] = []

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        self.attributs.append((tag, d))
        if tag not in VIDES:
            self.pile.append((tag, self.getpos()[0]))
        if re.fullmatch(r"h[1-6]", tag):
            self.titres.append(int(tag[1]))
        if tag == "a" and d.get("href"):
            self.hrefs.append(d["href"])
            if d.get("target") == "_blank":
                self.liens_blank.append(d)
        if tag in ("img", "script", "link", "source") and d.get("src"):
            self.srcs.append(d["src"])
        if tag == "link" and d.get("href"):
            self.srcs.append(d["href"])
        if tag == "img":
            self.images.append(d)
        if tag == "script" and (d.get("type") or "").strip() == "application/ld+json":
            self._dans_ld = True
            self._ld_courant = []

    def handle_endtag(self, tag):
        if tag == "script" and self._dans_ld:
            self._dans_ld = False
            self.ld.append("".join(self._ld_courant))
            # pas de return : la pile doit aussi être dépilée pour </script>
        if tag in VIDES:
            return
        if not self.pile:
            self.erreurs.append(f"</{tag}> orpheline ligne {self.getpos()[0]}")
            return
        if self.pile[-1][0] == tag:
            self.pile.pop()
            return
        self.erreurs.append(
            f"</{tag}> ligne {self.getpos()[0]} alors que <{self.pile[-1][0]}> "
            f"(ligne {self.pile[-1][1]}) est ouvert"
        )
        for i in range(len(self.pile) - 1, -1, -1):
            if self.pile[i][0] == tag:
                del self.pile[i:]
                break

    def handle_data(self, data):
        if self._dans_ld:
            self._ld_courant.append(data)


def main() -> int:
    if not os.path.isdir(DIST):
        print("dist/ introuvable : lancez `bun run build` d'abord.")
        return 1

    pages = sorted(glob.glob(os.path.join(DIST, "*.html")))
    noms = {os.path.basename(p) for p in pages}
    fichiers = {os.path.basename(f) for _, _, fs in os.walk(DIST) for f in fs}
    fichiers |= {os.path.relpath(f, DIST) for _, _, fs in os.walk(DIST) for f in fs}

    problemes: list[str] = []

    def signaler(message: str) -> None:
        problemes.append(message)

    # 1. Chaque page source est bien construite
    for source in sorted(glob.glob(os.path.join(RACINE, "*.html"))):
        if os.path.basename(source) not in noms:
            signaler(
                f"{os.path.basename(source)} : présente à la racine mais absente "
                "de dist/ (non déclarée dans vite.config.js ?)"
            )

    # 2. Contrôles page par page
    for chemin in pages:
        nom = os.path.basename(chemin)
        with open(chemin, encoding="utf-8") as f:
            html = f.read()

        p = Page()
        p.feed(html)

        for e in p.erreurs:
            signaler(f"{nom} : {e}")
        for tag, ligne in p.pile:
            signaler(f"{nom} : <{tag}> non fermé (ligne {ligne})")

        if not re.search(r"<title>[^<]{5,}</title>", html):
            signaler(f"{nom} : <title> absent ou trop court")
        if not re.search(r'<meta name="description" content="[^"]{20,}"', html):
            signaler(f"{nom} : meta description absente ou trop courte")
        if nom != "404.html" and not re.search(
            r'<link rel="canonical" href="https://syndicat-lce\.fr/', html
        ):
            signaler(f"{nom} : canonical absent ou hors syndicat-lce.fr")
        if not re.search(r'<html[^>]+lang="fr"', html):
            signaler(f"{nom} : attribut lang=\"fr\" absent")

        h1 = p.titres.count(1)
        if h1 != 1:
            signaler(f"{nom} : {h1} balise(s) <h1> au lieu d'une seule")
        for a, b in zip(p.titres, p.titres[1:]):
            if b - a > 1:
                signaler(f"{nom} : saut de niveau h{a} -> h{b}")

        if re.search(r'\sstyle="', html):
            signaler(f"{nom} : attribut style= en ligne (à remplacer par une classe)")

        for bloc in p.ld:
            try:
                json.loads(bloc)
            except json.JSONDecodeError as exc:
                signaler(f"{nom} : JSON-LD invalide ({exc})")

        for url in p.hrefs + p.srcs:
            if not url or url.startswith("#") or url.startswith(EXTERNES):
                continue
            cible = url.split("#")[0].split("?")[0]
            if cible.startswith("/"):
                cible = cible[1:]
            cible = cible.lstrip("./")
            if not cible:
                continue
            if cible not in fichiers and os.path.basename(cible) not in fichiers:
                signaler(f"{nom} : lien ou ressource introuvable -> {url}")

        for img in p.images:
            if "alt" not in img:
                signaler(f"{nom} : <img> sans alt ({img.get('src', '?')})")

        for lien in p.liens_blank:
            rel = (lien.get("rel") or "").lower()
            if "noopener" not in rel and "noreferrer" not in rel:
                signaler(f"{nom} : target=\"_blank\" sans rel=noopener ({lien.get('href')})")

    # 3. Sitemap
    sitemap = os.path.join(DIST, "sitemap.xml")
    if not os.path.isfile(sitemap):
        signaler("sitemap.xml absent")
    else:
        try:
            racine = ET.parse(sitemap).getroot()
            ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
            urls = [e.findtext(ns + "loc") or "" for e in racine.findall(ns + "url")]
            vues = set()
            for u in urls:
                if not u.startswith("https://syndicat-lce.fr/"):
                    signaler(f"sitemap : URL hors domaine -> {u}")
                    continue
                f = u.split("syndicat-lce.fr/", 1)[1] or "index.html"
                vues.add(f)
                if f not in noms:
                    signaler(f"sitemap : URL sans page -> {u}")
            attendues = noms - {"404.html"}
            for f in sorted(attendues - vues):
                signaler(f"sitemap : page absente -> {f}")
            if "404.html" in vues:
                signaler("sitemap : 404.html ne doit pas être listée")
            if len(urls) != len(set(urls)):
                signaler("sitemap : URL en double")
        except ET.ParseError as exc:
            signaler(f"sitemap.xml illisible ({exc})")

    robots = os.path.join(DIST, "robots.txt")
    if not os.path.isfile(robots):
        signaler("robots.txt absent")
    elif "Sitemap:" not in open(robots, encoding="utf-8").read():
        signaler("robots.txt ne déclare pas le sitemap")

    if not os.path.isfile(os.path.join(DIST, "llms.txt")):
        signaler("llms.txt absent")

    # 4. 404
    p404 = os.path.join(DIST, "404.html")
    if not os.path.isfile(p404):
        signaler("404.html absente")
    else:
        h404 = open(p404, encoding="utf-8").read()
        if 'name="robots" content="noindex"' not in h404:
            signaler("404.html : noindex absent")
        if '<base href="/">' not in h404:
            signaler("404.html : <base href=\"/\"> absent")

    # Rapport
    print(f"Pages contrôlées : {len(pages)}")
    if problemes:
        print(f"\n{len(problemes)} problème(s) :")
        for pb in problemes:
            print(f"  - {pb}")
        return 1
    print("Aucun problème détecté.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
