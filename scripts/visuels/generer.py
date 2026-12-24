#!/usr/bin/env python3
"""Génère les visuels de la série CCN à partir d'une table de spécifications.

Tout passe par `charte.py` : un seul jeu de styles, donc un fil conducteur
visuel d'un épisode à l'autre.

MISE À JOUR : la valeur du point et sa date sont en tête de fichier. Quand la
branche signe un nouvel accord de salaires, changer ces deux constantes relance
toute la grille des minima.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from charte import (nouveau, entete, pied, rangees, formule, paliers, encart, enregistrer)

# ─── données de branche (à mettre à jour à chaque accord de salaires) ───────
POINT = 16.17
POINT_DATE = "1er octobre 2026"
POINT_ACCORD = "avenant n° 66 du 17 septembre 2026"

import math
NIVEAUX = [
    ("E", "Employé", 120),
    ("T.1", "Technicien", 132),
    ("T.2", "Technicien", 146),
    ("T.3", "Technicien", 195),
    ("C.1", "Cadre", 220),
    ("C.2", "Cadre", 270),
    ("C.3", "Cadre", 340),
    ("C.4", "Cadre", 380),
]


def minimum(coef):
    return math.ceil(round(coef * POINT, 2))


def dec(x):
    return f"{x:.2f}".replace(".", ",")


def euros(n):
    return f"{n:,}".replace(",", " ") + " €"


M2 = "MODULE 2 · ENTRÉE DANS L'EMPLOI"
M3 = "MODULE 3 · RÉMUNÉRATION"


def post12():
    img, d = nouveau()
    y = entete(d, M2, "Le notaire salarié",
               "Un statut, pas un simple titre. Et un classement minimum garanti.")
    y = rangees(d, y, [
        ("Nomination par arrêté + serment", "C.2 min", "foncé",
         "le critère retenu depuis 2021"),
        ("Passerelle professionnelle", "C.2 min", "moyen",
         "même niveau que par le diplôme"),
        ("Avant l'avenant n° 42", "le diplôme", "clair",
         "déterminait seul le classement — c'est fini"),
    ], hauteur=132)
    encart(d, y + 20, "Ce que ça change",
           "Avant l'avenant n° 42, le niveau dépendait du diplôme détenu. Depuis, "
           "c'est la nomination par arrêté qui ouvre le classement C.2 minimum — "
           "y compris pour ceux qui accèdent au notariat par une passerelle "
           "professionnelle plutôt que par le diplôme.")
    pied(d, "Un titre n'est pas une classification : la nomination ouvre un plancher.",
         "Article 15.6 de la CCN — IDCC 2205, avenant n° 42 du 17 juin 2021")
    return enregistrer(img, "Post12", "2026_11_post_12_visuel_notaire_salarie_CCN.jpeg")


def post13():
    img, d = nouveau()
    y = entete(d, M2, "Votre contrat, mention par mention",
               "Quatorze mentions obligatoires. Combien figurent sur le vôtre ?")
    y = rangees(d, y, [
        ("Classification : niveau et coefficient", "1", "foncé",
         "c'est votre plancher de salaire"),
        ("Fonctions et description sommaire", "2", "moyen",
         "ce que vous faites réellement"),
        ("Durée de la période d'essai", "3", "moyen",
         "2, 3 ou 4 mois selon la catégorie"),
        ("Durée du travail et congés payés", "4", "clair", None),
        ("Salaire et périodicité de versement", "5", "clair", None),
        ("Organismes de cotisation et n° d'affiliation", "6", "clair",
         "la CRPCEN notamment"),
    ], hauteur=96, ecart=10)
    encart(d, y + 16, "Le conseil",
           "Demandez votre exemplaire signé dès l'embauche et conservez-le : c'est "
           "la référence en cas de désaccord sur vos fonctions ou votre rémunération.")
    pied(d, "Pas de contrat écrit ? La chambre de discipline peut être saisie.",
         "Article 4 de la CCN — IDCC 2205")
    return enregistrer(img, "Post13", "2026_11_post_13_visuel_contrat_travail_mentions_CCN.jpeg")


def post14():
    img, d = nouveau()
    y = entete(d, M3, "Le calcul de votre minimum",
               "Une multiplication, rien de plus.")
    y = formule(d, y + 10, "coefficient", "×", "valeur du point",
                "salaire minimum mensuel",
                note=f"T.2 : 146 × {dec(POINT)} € = {euros(minimum(146))} bruts")
    y = encart(d, y + 30, "Pourquoi ça monte",
           "La valeur du point est renégociée par les partenaires sociaux de la branche — "
           "négociation annuelle, puis clause de sauvegarde à l'automne. C'est elle qui "
           "fait évoluer tous les minima en même temps, sans négociation individuelle.")
    encart(d, y + 10, "35 heures, et au prorata",
           "La valeur du point correspond à la durée légale du travail. À temps partiel, "
           "le minimum est calculé au prorata — et toujours arrondi à l'euro supérieur.")
    pied(d, "La valeur du point est fixée par accord de branche.",
         f"{dec(POINT)} € au {POINT_DATE} — article 14.5 de la CCN")
    return enregistrer(img, "Post14", "2026_11_post_14_visuel_valeur_du_point_CCN.jpeg")


def post15():
    img, d = nouveau()
    y = entete(d, M3, "La grille des minima",
               f"Valeur du point {dec(POINT)} € au {POINT_DATE} — 35 heures.")
    tons = ["clair", "clair", "moyen", "moyen", "moyen", "foncé", "foncé", "foncé"]
    items = [(f"{niv} — {lib}", euros(minimum(coef)), tons[i],
              f"coefficient {coef}") for i, (niv, lib, coef) in enumerate(NIVEAUX)]
    y = rangees(d, y, items, hauteur=86, ecart=9)
    pied(d, "Ce sont des planchers : jamais moins, parfois plus.",
         f"{POINT_ACCORD} — non encore étendu au 31 octobre 2026")
    return enregistrer(img, "Post15", "2026_11_post_15_visuel_grille_salaires_CCN.jpeg")


def post16():
    img, d = nouveau()
    y = entete(d, M3, "Pourquoi les minima montent",
               "La valeur du point est renégociée par la branche, deux fois par an.")
    y = paliers(d, y + 14, [
        ("Février", "valeur du point\npour l'année", "clair"),
        ("Septembre", "clause de\nsauvegarde", "moyen"),
        ("1er octobre", f"{dec(POINT)} €\n+0,70 %", "orange"),
    ], hauteur=215)
    y = encart(d, y + 10, "Ce que ça change, en clair",
           "Le minimum d'un T.2 passe de 2 345 € à 2 361 € bruts par mois. "
           "Toute la grille suit en même temps, sans qu'aucun avenant individuel "
           "ne soit à signer.")
    y = encart(d, y + 6, "Une nuance à garder en tête",
           "La revalorisation garantit un nouveau plancher — pas une augmentation "
           "pour tous. Si votre salaire dépassait déjà le minimum, il ne bouge "
           "pas nécessairement.")
    encart(d, y + 6, "Les deux rendez-vous de la branche",
           "Première quinzaine de février : la valeur du point de l'année. "
           "Deuxième quinzaine de septembre : clause de sauvegarde, réajustement "
           "si le pouvoir d'achat l'exige.")
    pied(d, "La hausse s'applique sans démarche : aucun avenant individuel à signer.",
         "Article 14.1 et 14.2 de la CCN — avenant n° 66 du 17 septembre 2026")
    return enregistrer(img, "Post16", "2026_11_post_16_visuel_revalorisation_point_CCN.jpeg")


def post17():
    img, d = nouveau()
    y = entete(d, M3, "Le 13e mois",
               "Un droit conventionnel, pas une faveur. Et dû au prorata.")
    y = paliers(d, y + 20, [
        ("Toute l'année", "il s'acquiert\navec le salaire", "clair"),
        ("20 décembre", "versement\nau plus tard", "orange"),
        ("Départ en cours\nd'année", "acquis\nau prorata", "moyen"),
    ], hauteur=215)
    y = encart(d, y + 10, "Le prorata, comment ça marche",
           "Un salarié entré au 1er juillet ne perd pas son 13e mois : il en reçoit "
           "la moitié. Il s'acquiert au fur et à mesure que le salaire est versé.")
    encart(d, y + 6, "La base de calcul",
           "Égal au salaire habituel de décembre, hors gratifications "
           "exceptionnelles et heures supplémentaires occasionnelles. "
           "Rémunération variable : un douzième de l'annuel.")
    pied(d, "Égal au salaire habituel de décembre, hors primes exceptionnelles.",
         "Article 14.7 de la CCN — IDCC 2205")
    return enregistrer(img, "Post17", "2026_11_post_17_visuel_treizieme_mois_CCN.jpeg")


def post19():
    img, d = nouveau()
    y = entete(d, M3, "SMIC ou minimum conventionnel ?",
               "Toujours le plus favorable au salarié. Aucune exception.")
    y = formule(d, y + 10, "minimum conventionnel", "ou", "SMIC",
                "le plus élevé s'applique",
                note="Vous ne pouvez jamais être payé sous le SMIC")
    y = encart(d, y + 30, "Comment comparer",
           "Prenez votre minimum conventionnel — coefficient × valeur du point — "
           "et comparez-le au SMIC mensuel. Le montant le plus élevé est votre "
           "plancher. Aucun accord ne peut descendre en dessous.")
    encart(d, y + 6, "À refaire chaque 1er janvier",
           "Le SMIC est révisé tous les ans. Votre plancher réel peut donc changer "
           "en début d'année, même si la valeur du point n'a pas bougé.")
    pied(d, "Comparez les deux : le plus haut est votre plancher réel.",
         "Article 14 de la CCN et code du travail")
    return enregistrer(img, "Post19", "2026_11_post_19_visuel_smic_vs_conventionnel.jpeg")


def post20():
    img, d = nouveau()
    y = entete(d, M3, "Au-delà de 35 heures",
               "Les heures supplémentaires se paient, ou se récupèrent.")
    y = paliers(d, y + 20, [
        ("36e – 43e h", "+ 25 %", "clair"),
        ("44e h et au-delà", "+ 50 %", "moyen"),
        ("Récupération", "repos\néquivalent", "orange"),
    ], hauteur=215)
    y = encart(d, y + 10, "Attention à l'organisation à 39 h",
           "Si votre office maintient 39 h avec des jours de repos, les heures "
           "entre 35 et 39 h sont compensées en repos — pas payées comme heures "
           "supplémentaires. Vérifiez votre horaire de référence.")
    encart(d, y + 6, "Le réflexe",
           "Conservez vos relevés d'heures : cahier, badgeuse, courriels, "
           "planning. C'est la pièce maîtresse en cas de désaccord sur le décompte.")
    pied(d, "Payées ou récupérées — jamais oubliées.",
         "Article 14.9 de la CCN et code du travail")
    return enregistrer(img, "Post20", "2026_11_post_20_visuel_heures_supplementaires_CCN.jpeg")


def post21():
    img, d = nouveau()
    y = entete(d, M3, "Lire sa fiche de paie",
               "Quatre repères, deux minutes. Et souvent une surprise.")
    y = rangees(d, y, [
        ("La convention et votre coefficient", "1", "foncé",
         "IDCC 2205 en haut du bulletin"),
        ("Salaire de base ≥ coefficient × point", "2", "moyen",
         f"soit {euros(minimum(146))} pour un T.2"),
        ("Le 13e mois, sur la paie de décembre", "3", "clair", None),
        ("Les cotisations CRPCEN", "4", "clair",
         "elles remplacent une partie du régime général"),
    ], hauteur=104, ecart=10)
    encart(d, y + 8, "Et la prime d'ancienneté ?",
           "Elle n'existe pas dans la convention. L'ancienneté est reconnue par le "
           "savoir-faire (art. 15.2) : +10 points au coefficient après trois ans, "
           "intégrés au calcul du repère 2.")
    pied(d, "Conservez vos bulletins : ils font foi en cas de litige.",
         "Article 4 et 14 de la CCN — IDCC 2205")
    return enregistrer(img, "Post21", "2026_11_post_21_visuel_lire_bulletin_paie_CCN.jpeg")


def post18():
    img, d = nouveau()
    y = entete(d, M3, "Trois ans, dix points",
               "Pas une prime d'ancienneté : une reconnaissance du savoir-faire, "
               "attribuée une seule fois.")
    y = paliers(d, y + 10, [
        ("Années 1 à 3", "travail effectif\ncontinu", "clair"),
        ("Au terme de la 3e", "+ 10 points\nau coefficient", "orange"),
        ("Promotion ensuite", "les points\nsont absorbés", "moyen"),
    ], hauteur=215)
    y = encart(d, y + 8, "Exemple",
           "Un T.2 au coefficient 146 passe à 156 au terme de ses trois ans : "
           "+ 161,70 € bruts par mois à 16,17 € le point, soit 1 940 € sur l'année. "
           "Son minimum passe de 2 361 € à 2 523 €.")
    y = encart(d, y + 2, "Ce qui compte comme travail effectif",
           "RTT, repos compensateur, congés payés, jours chômés et payés, formation "
           "à la demande de l'employeur. Les autres absences — maternité, maladie, "
           "congé parental — prolongent d'autant le délai.")
    y = encart(d, y + 2, "Le réflexe",
           "Vous changez d'office avant vos trois ans ? Réclamez l'attestation qui "
           "mentionne les mois travaillés et le fait que les 10 points n'ont pas "
           "été versés. Sans elle, le délai repart de zéro chez le nouvel employeur.")
    pied(d, "Il n'existe pas de prime d'ancienneté en pourcentage dans la CCN.",
         "Article 15.2 de la CCN — IDCC 2205")
    return enregistrer(img, "Post18", "2027_01_post_18_visuel_savoir_faire_10_points_CCN.jpeg")



# ══════════════════ MODULE 4 — TEMPS & CONGÉS ══════════════════

M4 = "MODULE 4 · TEMPS & CONGÉS"
M5 = "MODULE 5 · SANTÉ & FAMILLE"


def post22():
    img, d = nouveau()
    y = entete(d, M4, "Combien devez-vous travailler ?",
               "35 heures, forfaits, plafonds : ce que la convention encadre.")
    y = paliers(d, y + 10, [
        ("Semaine civile", "9 h max\npar jour", "clair"),
        ("Forfait heures", "10 h max\n48 h / semaine", "moyen"),
        ("Forfait jours", "218 jours\npar an max", "orange"),
    ], hauteur=205)
    y = encart(d, y + 8, "Le principe",
           "La durée est fixée par la loi : 35 heures par semaine. Un accord "
           "d'entreprise — ou, à défaut, l'employeur — peut en fixer une autre, "
           "par écrit (art. 7).")
    y = encart(d, y + 6, "Aménager sans heures supplémentaires",
           "Répartition inégale, horaires individualisés (report de 4 h par semaine, "
           "16 h par mois), jours de repos RTT : moitié à la main de l'employeur, "
           "moitié à la vôtre (art. 8.1 et 8.2).")
    encart(d, y + 6, "Forfait-jours : des garde-fous",
           "C.2 à C.4 sur proposition, C.1 sur demande ; 218 jours (solidarité incluse) ; "
           "au moins 120 % du minimum ; décompte trimestriel, entretien annuel. "
           "Refuser n'est pas une faute.")
    pied(d, "Dans la semaine civile, 9 heures par jour au maximum.",
         "Articles 7 et 8 de la CCN — IDCC 2205")
    return enregistrer(img, "Post22", "2027_01_post_22_visuel_duree_travail_CCN.jpeg")


def post23():
    img, d = nouveau()
    y = entete(d, M4, "Temps partiel", "Mêmes droits, salaire au prorata.")
    y = paliers(d, y + 10, [
        ("Jusqu'à 1/10", "des heures\nà + 10 %", "clair"),
        ("Au-delà", "des heures\nà + 25 %", "moyen"),
        ("Plafond", "1/3 de la durée\ncontractuelle", "orange"),
    ], hauteur=215)
    y = encart(d, y + 8, "Ce que le temps partiel ne réduit pas",
           "Formation, promotion, ancienneté, droits aux congés : identiques. "
           "Et une priorité pour occuper un temps plein dans votre catégorie.")
    y = encart(d, y + 6, "Même à temps partiel",
           "Une journée de travail ne peut pas être fractionnée en plus de deux "
           "interruptions, et deux interruptions ne peuvent dépasser deux heures.")
    encart(d, y + 6, "À vérifier sur votre contrat",
           "La durée mensuelle, la répartition des horaires entre les jours, et la limite "
           "des heures complémentaires. Le temps partiel ne peut pas vous être imposé "
           "sans votre accord.")
    pied(d, "Une heure complémentaire se paie plus : +10 % ou +25 %.",
         "Article 9 de la CCN — IDCC 2205")
    return enregistrer(img, "Post23", "2027_02_post_23_visuel_temps_partiel_CCN.jpeg")


def post24():
    img, d = nouveau()
    y = entete(d, M4, "Vos congés payés", "Trente jours ouvrables, soit cinq semaines.")
    y = paliers(d, y + 10, [
        ("2,5 jours", "acquis par mois\nde travail", "clair"),
        ("30 jours", "ouvrables\npar an", "moyen"),
        ("12 jours", "consécutifs minimum\nentre mai et octobre", "orange"),
    ], hauteur=215)
    y = encart(d, y + 8, "Les dates se préparent",
           "Vos souhaits sont transmis avant le 1er février ; les dates sont fixées "
           "avant le 1er mars. Passé le 30 avril, les jours non pris sont perdus — "
           "sauf maladie, maternité ou accident du travail.")
    y = encart(d, y + 6, "Un piège fréquent",
           "La période de référence court du 1er juin au 31 mai, pas sur l'année civile. "
           "Un jour de congé posé en janvier se compte donc sur l'exercice précédent.")
    encart(d, y + 6, "Et si vous arrivez en cours d'année ?",
           "Les congés s'acquièrent au prorata : 2,5 jours ouvrables par mois de travail "
           "effectif. Une arrivée au 1er novembre ouvre donc droit à 17,5 jours, arrondis "
           "à 18.")
    pied(d, "Trente jours ouvrables, et pas un de moins.",
         "Article 18.1 de la CCN — IDCC 2205")
    return enregistrer(img, "Post24", "2027_02_post_24_visuel_conges_payes_CCN.jpeg")


def post25():
    img, d = nouveau()
    y = entete(d, M4, "Fractionner, ça paie", "Des jours en plus, si vous partez hors saison.")
    y = paliers(d, y + 10, [
        ("3 à 5 jours", "pris hors\n1er mai – 31 oct.", "clair"),
        ("+ 1 jour", "de congé\nsupplémentaire", "moyen"),
        ("6 jours et plus", "pris hors période", "orange"),
    ], hauteur=215)
    y = encart(d, y + 8, "La condition à ne pas rater",
           "Vous devez avoir pris au moins 12 jours ouvrables consécutifs entre le "
           "1er mai et le 31 octobre. Sans cela, pas de jours supplémentaires.")
    y = encart(d, y + 6, "Ce qui compte",
           "Seul le congé principal ouvre droit au bonus — pas la cinquième semaine. "
           "La convention renvoie à la loi (art. L. 3141-23) ; un accord d'entreprise "
           "peut en disposer autrement.")
    encart(d, y + 6, "Un exemple",
           "Vous prenez 3 semaines en août et 6 jours en novembre : ces 6 jours, pris hors "
           "de la période du 1er mai au 31 octobre, ouvrent droit à 2 jours de congé "
           "supplémentaires.")
    pied(d, "Deux jours de plus si vous prenez six jours hors saison.",
         "Article 18.2 de la CCN et code du travail, L. 3141-23")
    return enregistrer(img, "Post25", "2027_02_post_25_visuel_fractionnement_conges.jpeg")


def post26():
    img, d = nouveau()
    y = entete(d, M4, "Mariage, naissance, deuil", "Le barème complet, y compris les cas qu'on oublie.")
    y = rangees(d, y, [
        ("Mariage ou PACS", "4 jours", "moyen", "ouvrables, consécutifs"),
        ("Décès du conjoint", "5 jours", "foncé", "ouvrables"),
        ("Décès d'un enfant", "5 jours", "foncé", "7 jours ouvrés si moins de 25 ans"),
        ("Décès d'un frère ou d'une sœur", "3 jours", "moyen", None),
        ("Annonce d'un handicap", "2 jours", "clair", "ouvrables"),
        ("Hospitalisation d'un enfant", "2 jours", "clair", "rémunérés, moins de 14 ans"),
    ], hauteur=88, ecart=8)
    y = encart(d, y + 10, "Une différence à connaître",
           "Le texte prévoit 3 jours pour le décès du père ou de la mère du conjoint, mais "
           "1 jour seulement pour celui du partenaire de PACS. Une asymétrie du barème, "
           "à connaître avant de poser la question.")
    pied(d, "Le barème couvre aussi les grands-parents, les beaux-parents et le concubin.",
         "Article 19.1 de la CCN — avenant n° 52 du 13 juillet 2023")
    return enregistrer(img, "Post26", "2027_02_post_26_visuel_evenements_familiaux_CCN.jpeg")


def post27():
    img, d = nouveau()
    y = entete(d, M4, "Enfant malade",
               "Une absence autorisée, mais pas toujours payée. La nuance est là.")
    y = paliers(d, y + 10, [
        ("3 jours / an", "enfant malade\nnon rémunérés", "clair"),
        ("5 jours / an", "si moins d'un an\nou 3 enfants", "moyen"),
        ("2 jours payés", "hospitalisation\nmoins de 14 ans", "orange"),
    ], hauteur=215)
    y = encart(d, y + 8, "Ce que la convention prévoit",
           "L'absence pour enfant malade est autorisée jusqu'à 3 jours par an, 5 dans "
           "les cas ci-dessus — mais elle n'est pas rémunérée. Elle ne peut pas non plus "
           "être déduite de vos congés payés.")
    y = encart(d, y + 6, "Et une vraie protection",
           "En cas d'hospitalisation d'un enfant de moins de 14 ans, vous avez droit à "
           "2 jours rémunérés par année civile et par enfant.")
    encart(d, y + 6, "Le réflexe",
           "Prévenez l'employeur sans attendre et transmettez un justificatif médical. "
           "Une absence autorisée ne doit pas être portée en absence injustifiée.")
    pied(d, "Autorisée ne veut pas dire payée — sauf hospitalisation.",
         "Articles 19.2 et 19.3 de la CCN — IDCC 2205")
    return enregistrer(img, "Post27", "2027_03_post_27_visuel_enfant_malade_CCN.jpeg")


def post28():
    img, d = nouveau()
    y = entete(d, M4, "Télétravail",
               "La convention ne le prévoit pas — un accord de branche de 2018, si.")
    y = rangees(d, y, [
        ("Présence obligatoire dans l'office", "8 jours / mois", "foncé",
         "dont au moins 1 jour par semaine"),
        ("Réponse de l'employeur à une demande", "2 mois", "moyen",
         "par écrit, et motivée en cas de refus"),
        ("Préavis si retour imposé au bureau", "1 mois", "moyen", None),
        ("Équipements et frais", "à sa charge", "clair",
         "le matériel personnel ne peut être imposé"),
        ("Accident au domicile", "présumé AT", "clair", "pendant l'activité"),
    ], hauteur=104, ecart=10)
    y = encart(d, y + 10, "Par où commencer",
           "La demande doit être écrite et motivée. L'employeur répond par écrit dans les "
           "deux mois — et doit motiver un refus. Passé ce délai sans réponse, relancez.")
    pied(d, "Ne peut être imposé, ni servir de motif de rupture.",
         "Accord de branche du 14 juin 2018 — en vigueur depuis le 1er juillet 2018")
    return enregistrer(img, "Post28", "2027_03_post_28_visuel_teletravail_CCN.jpeg")


def post29():
    img, d = nouveau()
    y = entete(d, M5, "Maladie : votre salaire",
               "Maintenu à 100 %, dès six mois d'ancienneté — sous conditions.")
    y = paliers(d, y + 10, [
        ("Moins de 6 mois", "les IJ seulement", "clair"),
        ("Dès 6 mois", "100 % du brut", "moyen"),
        ("Sans droit aux IJ", "50 %, 30 jours", "orange"),
    ], hauteur=215)
    y = encart(d, y + 8, "Le droit, précisément",
           "Six mois de présence dans l'office ouvrent droit au maintien du salaire "
           "brut, pendant six mois consécutifs ou non sur douze mois — à condition "
           "d'avoir droit aux indemnités journalières.")
    y = encart(d, y + 6, "Et la carence",
           "Quatre jours calendaires pour les arrêts de moins de 21 jours, sauf au "
           "premier arrêt, et sauf accident du travail ou maladie de longue durée.")
    encart(d, y + 6, "Ce qu'il faut transmettre",
           "L'arrêt doit parvenir à la CRPCEN sous 48 heures, par courrier, en avis sécurisé. "
           "Sans cela, les indemnités ne sont pas versées — et le maintien de salaire "
           "n'a plus de base.")
    pied(d, "Six mois d'ancienneté, six mois de salaire maintenu.",
         "Article 20 de la CCN — IDCC 2205")
    return enregistrer(img, "Post29", "2027_03_post_29_visuel_maintien_salaire_CCN.jpeg")


def post30():
    img, d = nouveau()
    y = entete(d, M5, "Le premier arrêt est sans carence",
               "Et quand les 4 jours s'appliquent — ou pas.")
    y = paliers(d, y + 10, [
        ("Premier arrêt", "0 jour\nde carence", "clair"),
        ("Arrêts suivants*", "4 jours\ncalendaires", "orange"),
        ("AT / maladie longue durée", "0 jour\nde carence", "clair"),
    ], hauteur=205)
    y = encart(d, y + 8, "La règle (art. 20.4)",
           "Les 4 jours de carence ne visent que les arrêts de moins de 21 jours, dans "
           "l'année qui suit le premier arrêt de travail.")
    y = encart(d, y + 6, "La carence, c'est quoi ?",
           "Un délai pendant lequel l'employeur ne verse pas le maintien de salaire. "
           "Pendant ce délai, la CRPCEN et la prévoyance versent leurs indemnités.")
    encart(d, y + 6, "Le maintien a ses conditions",
           "Six mois de présence ; six mois de maintien, consécutifs ou non, sur les douze "
           "premiers mois à compter du premier arrêt.")
    pied(d, "* dans l'année qui suit le premier arrêt, pour les arrêts de moins de 21 jours.",
         "Article 20 de la CCN — IDCC 2205")
    return enregistrer(img, "Post30", "2027_03_post_30_visuel_premier_arret_sans_carence_CCN.jpeg")


def post31():
    img, d = nouveau()
    y = entete(d, M5, "Maternité et adoption :",
               "Salaire maintenu, congés préservés.")
    y = paliers(d, y + 10, [
        ("Congé maternité", "Salaire\nmaintenu", "clair"),
        ("Congé d'adoption", "Mêmes\nrègles", "moyen"),
        ("Congés payés", "Aucune\ndiminution", "clair"),
    ], hauteur=205)
    y = encart(d, y + 8, "Article 23.1 : le salaire",
           "Pendant le congé légal de maternité, l'employeur verse une somme égale au "
           "salaire brut et perçoit les indemnités journalières en votre nom.")
    y = encart(d, y + 6, "Article 23.2 : jamais une maladie",
           "Le congé de maternité n'est jamais assimilé à un congé maladie : aucune "
           "diminution de la durée des congés payés.")
    encart(d, y + 6, "Article 23.3 : l'adoption",
           "Le congé d'adoption suit exactement les mêmes règles.")
    pied(d, "Le congé de maternité ne réduit jamais vos congés payés.",
         "Article 23 de la CCN — IDCC 2205")
    return enregistrer(img, "Post31", "2027_03_post_31_visuel_maternite_adoption_CCN.jpeg")


def post32():
    img, d = nouveau()
    y = entete(d, M5, "Devenir parent :",
               "3 jours, puis 25 jours.")
    y = paliers(d, y + 10, [
        ("Congé de naissance", "3 jours\nouvrables", "clair"),
        ("Congé de paternité", "25 jours\ncalendaires", "moyen"),
        ("Naissance multiple", "32 jours\ncalendaires", "orange"),
    ], hauteur=205)
    y = encart(d, y + 8, "L'ordre à respecter",
           "1. Les 3 jours de congé de naissance (art. 19.1 ; C. trav.). 2. Les 4 jours "
           "consécutifs qui suivent. 3. Les 21 jours calendaires, fractionnables.")
    y = encart(d, y + 6, "Un droit du code du travail",
           "Le congé de naissance de 3 jours est prévu par le code du travail "
           "(L. 3142-1, 3°) ; la convention le rappelle.")
    encart(d, y + 6, "À ne pas confondre",
           "Le congé de naissance (3 jours) et le congé de paternité (25 jours) sont "
           "deux droits distincts, qui se cumulent dans cet ordre.")
    pied(d, "4 jours consécutifs, puis 21 jours — 32 jours si naissance multiple.",
         "Article 19.1 de la CCN ; C. trav. L. 3142-1 et L. 1225-35")
    return enregistrer(img, "Post32", "2027_04_post_32_visuel_conge_naissance_paternite_CCN.jpeg")


def post33():
    img, d = nouveau()
    y = entete(d, M5, "Prévoyance :",
               "Décès, arrêt, invalidité.")
    y = paliers(d, y + 10, [
        ("Prévoyance", "0,75 %\nemployeur", "clair"),
        ("Part salariale*", "0,15 %\nen 2026", "orange"),
        ("Dépendance", "0,10 %\nemployeur", "clair"),
    ], hauteur=205)
    y = encart(d, y + 8, "Trois risques couverts",
           "Décès (capital, rente éducation), incapacité temporaire (indemnités "
           "journalières), invalidité permanente (rente).")
    y = encart(d, y + 6, "Qui paie ? (art. 37.1)",
           "Principe : cotisations à la charge de l'employeur. Par accord de branche, une "
           "participation salariale est possible : 0,15 % en 2026, pour un total de 0,90 %.")
    encart(d, y + 6, "Dépendance totale",
           "Un second contrat collectif obligatoire couvre le risque de dépendance.")
    pied(d, "* taux 2026 de l'accord du 22 janvier 2026 — à revérifier avant diffusion en 2027.",
         "Article 37 de la CCN — accords du 17/12/2009 et du 22/01/2026")
    return enregistrer(img, "Post33", "2027_04_post_33_visuel_prevoyance_CCN.jpeg")


def post34():
    img, d = nouveau()
    y = entete(d, M5, "Mutuelle santé :",
               "L'employeur en paie la moitié.")
    y = paliers(d, y + 10, [
        ("Employeur", "50 %\nde la cotisation", "clair"),
        ("Salarié", "50 %\nde la cotisation", "moyen"),
        ("Solidarité", "2 %\ndes cotisations", "clair"),
    ], hauteur=205)
    y = encart(d, y + 8, "Deux formules",
           "« Isolé » ou « famille » (conjoint, Pacs, concubin, enfants à charge). "
           "L'adhésion est obligatoire, sauf dispense prévue.")
    y = encart(d, y + 6, "Qui paie ? (art. 6.2)",
           "L'employeur prend en charge la moitié de la cotisation, après déduction des "
           "prélèvements mutualisés ; l'autre moitié reste à votre charge.")
    encart(d, y + 6, "Fin du contrat",
           "Portabilité gratuite de la couverture, dans la limite de douze mois (art. 3.5.1).")
    pied(d, "Cotisées à parts égales : moitié employeur, moitié salarié.",
         "Accord du 9 septembre 2015 — complémentaire santé")
    return enregistrer(img, "Post34", "2027_04_post_34_visuel_mutuelle_sante_CCN.jpeg")


POSTS = {
    12: post12, 13: post13, 14: post14, 15: post15, 16: post16,
    17: post17, 18: post18, 19: post19, 20: post20, 21: post21,
    22: post22, 23: post23, 24: post24, 25: post25, 26: post26,
    27: post27, 28: post28, 29: post29, 30: post30, 31: post31,
    32: post32, 33: post33, 34: post34,
}

if __name__ == "__main__":
    demandes = [int(a) for a in sys.argv[1:]] or sorted(POSTS)
    for n in demandes:
        if n not in POSTS:
            print(f"post {n} : aucune spécification (voir le README du dossier)")
            continue
        print(f"── post {n}")
        POSTS[n]()
