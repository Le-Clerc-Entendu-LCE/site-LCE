#!/usr/bin/env python3
"""Visuel hors-série — les après-midis des 24 et 31 décembre.

Article 18.7 de la CCN du notariat (IDCC 2205) :
  - fêtes légales (L. 3133-1 C. trav.), samedis veilles de Pâques et de Pentecôte :
    chômés et payés sans récupération ;
  - après-midis des 24 et 31 décembre : chômés et payés.
Faits vérifiés le 22/12/2026.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from charte import nouveau, entete, pied, paliers, encart, enregistrer

IMG, d = nouveau()
y = entete(d, "HORS SÉRIE", "Les après-midis des 24 et 31 décembre",
           "Ne sont pas travaillés dans les offices notariaux — et ils sont payés.")

y = paliers(d, y + 10, [
    ("24 décembre", "après-midi\nchômé et payé", "clair"),
    ("31 décembre", "après-midi\nchômé et payé", "clair"),
    ("En plus", "samedis veilles\nde Pâques et Pentecôte", "moyen"),
], hauteur=215)

y = encart(d, y + 8, "Ce que dit l'article 18.7",
           "Les fêtes légales, les samedis veilles de Pâques et de Pentecôte sont chômés "
           "et payés sans récupération. Les après-midis des 24 et 31 décembre sont "
           "également chômés et payés.")

y = encart(d, y + 6, "Un avantage à connaître",
           "Ces jours chômés et payés s'ajoutent aux congés payés et au 13e mois prévus "
           "par la convention collective du notariat (IDCC 2205).")

encart(d, y + 6, "À vérifier",
       "Seuls les après-midis sont visés : le matin des 24 et 31 décembre reste travaillé, "
       "sauf accord plus favorable dans l'office.")

pied(d, "Deux après-midis et deux samedis, chômés et payés — en plus du 13e mois.",
     "Article 18.7 de la CCN — IDCC 2205")

enregistrer(IMG, "Hors-serie", "2026_12_hors_serie_apres_midi_24_31_decembre.jpeg")
