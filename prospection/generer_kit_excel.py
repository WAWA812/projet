from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter
from datetime import date

F = "Arial"
NAVY = "121216"; ORANGE = "F77F00"; LIGHT = "EAF0F7"; YEL = "FFF5CC"
thin = Side(style="thin", color="C9D3DF"); B = Border(left=thin, right=thin, top=thin, bottom=thin)
def hdr(ws, row, cols):
    for c in range(1, cols+1):
        x = ws.cell(row=row, column=c)
        x.font = Font(name=F, bold=True, color="FFFFFF", size=10)
        x.fill = PatternFill("solid", fgColor=NAVY)
        x.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        x.border = B
def title(ws, text, sub=None, span=8):
    ws["A1"] = text; ws["A1"].font = Font(name=F, bold=True, size=16, color=NAVY)
    if sub:
        ws["A2"] = sub; ws["A2"].font = Font(name=F, italic=True, size=10, color="555555")
    ws.sheet_view.showGridLines = False
def body(ws, r1, r2, c1, c2, wrap=True):
    for r in range(r1, r2+1):
        for c in range(c1, c2+1):
            x = ws.cell(row=r, column=c)
            if x.font is None or not x.font.bold:
                x.font = Font(name=F, size=10)
            x.alignment = Alignment(vertical="top", wrap_text=wrap)
            x.border = B
def widths(ws, ws_w):
    for i, w in enumerate(ws_w, 1): ws.column_dimensions[get_column_letter(i)].width = w

SIGN = ("Wawa Rodolphe\nFondateur & Directeur Général – Expressions Digitales SARL\n"
        "Maintenance • Développement web & applications • Sécurité informatique • Formation\n"
        "info@expressionsdigitales.com | www.expressionsdigitales.com | www.wawarodolphe.com\n"
        "Tél. : +225 01 71 34 13 89 / +225 07 14 10 77 70 | Abidjan, Côte d'Ivoire\n\n"
        "Vous ne souhaitez plus recevoir nos messages ? Répondez simplement « STOP » et nous vous retirerons de notre liste.")

SECTEURS = ["Santé (cliniques, cabinets, pharmacies)", "Éducation (écoles, centres de formation)",
            "Cabinets (avocats, comptables, notaires)", "Hôtellerie & restauration",
            "PME commerce & distribution", "ONG & associations", "Immobilier & BTP", "Autre"]
COMMUNES = ["Plateau","Cocody","Marcory","Treichville","Koumassi","Port-Bouët","Yopougon","Abobo",
            "Adjamé","Attécoubé","Bingerville","Anyama","Songon","Hors Abidjan"]
STATUTS = ["À contacter","Contacté","Relance 1","Relance 2","Réponse – intéressé","RDV fixé",
           "Devis envoyé","Client gagné","Pas intéressé","Désinscrit (STOP)"]
OFFRES = ["Contrat de maintenance","Dépannage / maintenance corrective","Site web / application",
          "Audit sécurité","Réseau & installation","Formation","Intégration IA","Pack sur mesure"]
SOURCES = ["Annuaire en ligne","Goafricaonline","Google Maps","LinkedIn","Facebook","Site de l'entreprise",
           "Annuaire CCI / CGECI","Recommandation","Salon / événement","Autre"]

wb = Workbook()

# ---------- 1. Mode d'emploi ----------
ws = wb.active; ws.title = "Mode d'emploi"
title(ws, "Kit de prospection – Expressions Digitales SARL",
      f"Préparé pour Wawa Rodolphe, Abidjan – version du {date.today().strftime('%d/%m/%Y')}")
rows = [
 ("COMMENT UTILISER CE CLASSEUR", ""),
 ("1. Prospects", "Votre fichier clients potentiels (CRM). Remplissez UNIQUEMENT les cellules sur fond jaune. Les dates de relance se calculent seules. La ligne 5 est un EXEMPLE fictif. Les lignes 6 à 24 sont 19 vrais prospects trouvés en ligne (Santé, Éducation, Cabinets, Hôtellerie) : vérifiez chaque email avant envoi."),
 ("2. Tableau de bord", "Se met à jour automatiquement : nombre de prospects par statut et par secteur, taux de réponse, taux de conversion."),
 ("3. Ciblage secteurs", "Pour chaque secteur : ses problèmes informatiques, votre offre clé, l'accroche à utiliser et le décideur à viser."),
 ("4. Sources", "Où trouver des entreprises et leurs adresses email professionnelles publiques à Abidjan."),
 ("5. Modèles emails", "Un email de premier contact par secteur, prêt à copier. Remplacez les champs entre { }."),
 ("6. Relances", "Relances J+5 et J+12 + réponses types (intéressé, « pas maintenant », demande de désinscription)."),
 ("7. Offres", "Vos offres packagées. Complétez les prix « à partir de » si vous le souhaitez (sinon : devis gratuit)."),
 ("8. Délivrabilité", "Liste de contrôle technique à faire AVANT le premier envoi pour ne pas tomber en spam."),
 ("", ""),
 ("RÈGLES D'OR", ""),
 ("Ciblage", "Mieux vaut 20 emails bien ciblés et personnalisés par jour que 500 envois identiques."),
 ("Adresses", "Privilégiez les adresses professionnelles PUBLIÉES par l'entreprise pour être contactée (contact@, info@, direction@). Notez toujours la source."),
 ("Légalité", "Côte d'Ivoire : loi n°2013-450 (données personnelles, régulateur ARTCI) et loi n°2013-546 (transactions électroniques, encadre la prospection par email). Chaque email doit identifier l'expéditeur et offrir une désinscription simple. Toute demande « STOP » est traitée sous 48 h. À faire valider par un juriste."),
 ("Volume", "Semaine 1 : 10 à 15 emails/jour. Semaine 2 : 20 à 30. Ensuite 40 à 50 max depuis une boîte classique. Au-delà : outil d'emailing (Brevo, Mailchimp…)."),
 ("Suivi", "Mettez à jour le statut de chaque prospect le jour même. Une réponse = appel téléphonique sous 24 h."),
 ("", ""),
 ("HYPOTHÈSE", "Adresse d'envoi retenue : info@expressionsdigitales.com (compris d'après votre message dicté – à corriger dans les modèles si elle est différente)."),
 ("PLAN SUR 30 JOURS", ""),
 ("Jours 1–3", "Configurer SPF, DKIM, DMARC (onglet Délivrabilité). Créer/compléter la fiche Google Business Profile et la page LinkedIn d'Expressions Digitales."),
 ("Jours 4–7", "Constituer les 100 premiers prospects (2 secteurs prioritaires : Santé et Éducation). Premiers envois : 10 à 15/jour."),
 ("Jours 8–21", "Monter à 20–30 envois/jour. Ajouter Cabinets, Hôtellerie, PME. Relances J+5 / J+12. Appeler chaque réponse positive."),
 ("Jours 22–30", "Bilan dans le Tableau de bord : garder les secteurs et les objets d'email qui répondent le mieux, abandonner les autres. Objectif réaliste : 5–10 % de réponses, 3 à 5 rendez-vous."),
]
r = 4
for a, b in rows:
    ws.cell(row=r, column=1, value=a); ws.cell(row=r, column=2, value=b)
    if a and not b:
        ws.cell(row=r, column=1).font = Font(name=F, bold=True, size=12, color=ORANGE)
    else:
        ws.cell(row=r, column=1).font = Font(name=F, bold=True, size=10, color=NAVY)
        ws.cell(row=r, column=2).font = Font(name=F, size=10)
        ws.cell(row=r, column=2).alignment = Alignment(wrap_text=True, vertical="top")
        ws.cell(row=r, column=1).alignment = Alignment(vertical="top")
    r += 1
widths(ws, [22, 110])
from openpyxl.drawing.image import Image as XLImage
from openpyxl.drawing.spreadsheet_drawing import OneCellAnchor, AnchorMarker
from openpyxl.drawing.xdr import XDRPositiveSize2D
from openpyxl.utils.units import pixels_to_EMU
_logo = XLImage("/home/user/projet/prospection/logo_officiel/Logo_ED_transparent_pour_fond_clair.png")
_logo.width, _logo.height = 230, int(230 * _logo.height / _logo.width)
_logo.anchor = OneCellAnchor(_from=AnchorMarker(col=1, colOff=pixels_to_EMU(560), row=0, rowOff=pixels_to_EMU(4)),
                             ext=XDRPositiveSize2D(pixels_to_EMU(_logo.width), pixels_to_EMU(_logo.height)))
ws.add_image(_logo)
ws.row_dimensions[1].height = 34; ws.row_dimensions[2].height = 30

# ---------- 2. Prospects ----------
ws = wb.create_sheet("Prospects")
title(ws, "Fichier prospects (CRM)", "Fond jaune = à remplir. Dates de relance calculées automatiquement (J+5 et J+12). Ligne 5 = exemple fictif. Lignes 6 à 24 = premiers prospects réels trouvés en ligne (à vérifier avant envoi).")
cols = ["N°","Entreprise","Secteur","Commune","Site web","Email pro (publié)","Téléphone","Contact / fonction",
        "Source de l'email","Offre proposée","Date 1er contact","Relance 1 (J+5)","Relance 2 (J+12)","Statut","Prochaine action","Notes"]
for i, c in enumerate(cols, 1): ws.cell(row=4, column=i, value=c)
hdr(ws, 4, len(cols))
N = 300
for rr in range(5, 5+N):
    ws.cell(row=rr, column=1, value=rr-4)
    ws.cell(row=rr, column=12, value=f'=IF(K{rr}="","",K{rr}+5)')
    ws.cell(row=rr, column=13, value=f'=IF(K{rr}="","",K{rr}+12)')
    for c in range(1, len(cols)+1):
        x = ws.cell(row=rr, column=c); x.font = Font(name=F, size=10); x.border = B
        x.alignment = Alignment(vertical="top")
        if c not in (1, 12, 13): x.fill = PatternFill("solid", fgColor=YEL)
    for c in (11, 12, 13): ws.cell(row=rr, column=c).number_format = "dd/mm/yyyy"
ex = ["EXEMPLE – Clinique fictive Les Palmiers", SECTEURS[0], "Cocody", "www.exemple-clinique.ci",
      "contact@exemple-clinique.ci", "+225 07 00 00 00 00", "Directeur administratif", "Site de l'entreprise",
      "Contrat de maintenance", date(2026,12,1), None, None, "Contacté", "Appeler si pas de réponse au J+5", "Ligne d'exemple : à remplacer"]
for i, v in enumerate(ex, 2):
    if i in (12, 13): continue
    ws.cell(row=5, column=i, value=v)
for c in range(2, len(cols)+1): ws.cell(row=5, column=c).font = Font(name=F, size=10, italic=True, color="7F7F7F")

REAL = [
 ("Clinique Médicale Spécialisée (CMS)", SECTEURS[0], "Cocody", "cms-ci.net", "cliniquemedicalespecialisee@gmail.com", "+225 27 22 41 72 96", "Direction", "Site de l'entreprise", "Contrat de maintenance", "Deux-Plateaux, rue K22. Source : cms-ci.net"),
 ("Centre Médical Seven", SECTEURS[0], "Cocody", "centre-medical-seven.com", "cms7seven@gmail.com", "", "Direction", "Site de l'entreprise", "Contrat de maintenance", "Angré, nouveau CHU. Nom du site (« Clinique Premium ») différent : vérifier. Source : centre-medical-seven.com"),
 ("Polyclinique Avicennes", SECTEURS[0], "Marcory", "", "dgavicennes@gmail.com", "+225 27 21 21 13 00", "Direction générale", "Annuaire en ligne", "Audit sécurité", "81 bd Achame. Source : sante.mamafrica.net"),
 ("Polymed Marcory", SECTEURS[0], "Marcory", "", "clinique@polymed.ci", "", "Direction", "Annuaire en ligne", "Contrat de maintenance", "Téléphones contradictoires selon les sources. Source : mupemenetci.org"),
 ("EMY Polyclinique", SECTEURS[0], "Yopougon", "emypolyclinique.com", "contact@emypolyclinique.com", "+225 27 23 40 81 40", "Direction", "Site de l'entreprise", "Contrat de maintenance", "Source : emypolyclinique.com"),
 ("Polyclinique Farah", SECTEURS[0], "Marcory", "polycliniquefarah.com", "", "+225 27 21 26 00 93", "Direction", "Site de l'entreprise", "Audit sécurité", "Aucun email trouvé : appeler ou passer par le formulaire du site. Source : polycliniquefarah.com"),
 ("Groupe Scolaire Les Papillons", SECTEURS[1], "Cocody", "gslespapillons.edu.ci", "info@gslespapillons.edu.ci", "+225 27 22 42 50 51", "Fondateur / directeur", "Site de l'entreprise", "Contrat de maintenance", "Siège 2 Plateaux. Source : gslespapillons.edu.ci"),
 ("Groupe Scolaire Confessionnel Hinneh", SECTEURS[1], "Abobo", "gsc.hinneh.ci", "info@gsc.hinneh.ci", "", "Direction", "Site de l'entreprise", "Site web / application", "Abobo Biabou. Source : gsc.hinneh.ci/contact"),
 ("Groupe Scolaire Sikany", SECTEURS[1], "Songon", "groupesikany.com", "gs.sikany@gmail.com", "", "Direction", "Site de l'entreprise", "Contrat de maintenance", "Songon Institut Pasteur. Source : groupesikany.com/contact.html"),
 ("Groupe École d'Abidjan (GEA)", SECTEURS[1], "Cocody", "gea-ci.com", "info@gea-ci.com", "+225 05 74 27 04 97", "Direction", "Annuaire en ligne", "Formation", "Enseignement supérieur. La page contact du site est incohérente : vérifier. Source : legrandfrere.africa"),
 ("CI-EXCELSIOR", SECTEURS[2], "Plateau", "excelsior.expert", "info@excelsior.expert", "+225 27 20 22 63 67", "Associé gérant", "Site de l'entreprise", "Audit sécurité", "Immeuble Acacia, bd Clozel. Source : excelsior.expert"),
 ("Horizon Comptable Afrique", SECTEURS[2], "Plateau", "horizon-cabinet.com", "direction@horizon-cabinet.com", "+225 07 08 09 45 21", "Direction", "Site de l'entreprise", "Audit sécurité", "Autre adresse : contact@horizon-cabinet.com. Source : horizon-cabinet.com"),
 ("WIN Expertise CI", SECTEURS[2], "Plateau", "winexpertise-ci.com", "info@winexpertise-ci.com", "+225 27 24 32 22 13", "Associé gérant", "Site de l'entreprise", "Audit sécurité", "Source : winexpertise-ci.com/contact"),
 ("CIDEC CI", SECTEURS[2], "Plateau", "", "info@cidec-ci.net", "+225 27 20 22 59 92", "Direction", "Facebook", "Contrat de maintenance", "Source : page Facebook CIDEC CI"),
 ("ABCD Consulting", SECTEURS[2], "Plateau", "", "infos@abcdconsulting.ci", "+225 27 20 23 77 55", "Direction", "Facebook", "Site web / application", "Indénié, rue des Avodirés. Pas de site trouvé : proposer un site vitrine. Source : facebook.com/abcdconsultingci"),
 ("MK Audit et Expertise Comptable", SECTEURS[2], "Cocody", "mkexpertise.com", "info@mkexpertise.com", "", "Associé gérant", "Site de l'entreprise", "Audit sécurité", "2 Plateaux. Source : mkexpertise.com/contact"),
 ("FIDECA", SECTEURS[2], "", "fideca.com", "info@fideca.com", "", "Associé gérant", "Site de l'entreprise", "Audit sécurité", "Avenue Nanan Yamousso, commune à confirmer. Source : fideca.com"),
 ("Bel Hôtel Marcory", SECTEURS[3], "Marcory", "belhotelmarcory.com", "reservation@belhotelmarcory.com", "", "Gérant", "Site de l'entreprise", "Site web / application", "ACCROCHE : leur page contact affiche encore un téléphone fictif (+225 XX XX…). Proposer de corriger et d'améliorer le site. Source : belhotelmarcory.com/contact"),
 ("INNOPLAZA Appart'hôtel", SECTEURS[3], "Marcory", "inno-plaza.com", "reservation@inno-plaza.com", "+225 07 00 15 54 44", "Gérant", "Site de l'entreprise", "Réseau & installation", "Sites à Cocody, Zone 4, Biétry. Source : inno-plaza.com"),
]
for k, row in enumerate(REAL):
    rr = 6 + k
    for ci, v in zip((2,3,4,5,6,7,8,9,10,16), row):
        ws.cell(row=rr, column=ci, value=v if v != "" else None)
    ws.cell(row=rr, column=14, value="À contacter")
    ws.cell(row=rr, column=15, value="Vérifier l'email puis envoyer le 1er message")

# lists sheet for validations
L = wb.create_sheet("Listes")
for col, (name, vals) in enumerate([("Secteurs",SECTEURS),("Communes",COMMUNES),("Statuts",STATUTS),("Offres",OFFRES),("Sources",SOURCES)], 1):
    L.cell(row=1, column=col, value=name).font = Font(name=F, bold=True)
    for i, v in enumerate(vals, 2): L.cell(row=i, column=col, value=v).font = Font(name=F)
L.sheet_state = "hidden"
def dv(colL, listcol, n):
    d = DataValidation(type="list", formula1=f"=Listes!${listcol}$2:${listcol}${n+1}", allow_blank=True)
    d.error = "Choisissez une valeur dans la liste"; ws.add_data_validation(d); d.add(f"{colL}5:{colL}{4+N}")
dv("C","A",len(SECTEURS)); dv("D","B",len(COMMUNES)); dv("N","C",len(STATUTS)); dv("J","D",len(OFFRES)); dv("I","E",len(SOURCES))
dd = DataValidation(type="date", operator="greaterThan", formula1="DATE(2020,1,1)", allow_blank=True)
dd.error = "Saisissez une date (jj/mm/aaaa)"; ws.add_data_validation(dd); dd.add(f"K5:K{4+N}")
rng = f"A5:P{4+N}"
for txt, color in [("Client gagné","C6EFCE"),("RDV fixé","DDEBF7"),("Réponse – intéressé","DDEBF7"),("Devis envoyé","DDEBF7"),
                   ("Pas intéressé","EDEDED"),("Désinscrit (STOP)","F8CBAD")]:
    ws.conditional_formatting.add(rng, FormulaRule(formula=[f'$N5="{txt}"'], fill=PatternFill("solid", fgColor=color)))
ws.freeze_panes = "C5"; ws.auto_filter.ref = f"A4:P{4+N}"
widths(ws, [5,30,26,13,24,28,18,22,20,24,13,13,13,20,28,30])
ws.row_dimensions[4].height = 32

# ---------- 3. Tableau de bord ----------
ws = wb.create_sheet("Tableau de bord")
title(ws, "Tableau de bord commercial", "Calculé automatiquement à partir de l'onglet Prospects – ne rien saisir ici.")
P = f"Prospects!$N$5:$N${4+N}"; S = f"Prospects!$C$5:$C${4+N}"; E = f"Prospects!$B$5:$B${4+N}"
ws["A4"] = "Indicateur"; ws["B4"] = "Valeur"; hdr(ws, 4, 2)
kpis = [
 ("Prospects enregistrés", f"=COUNTA({E})-COUNTIF({E},\"EXEMPLE*\")", "0"),
 ("Prospects contactés", f'=COUNTIFS({P},"<>",{E},"<>EXEMPLE*")-COUNTIFS({P},"À contacter",{E},"<>EXEMPLE*")', "0"),
 ("Réponses positives (intéressé + RDV + devis + gagné)", f'=COUNTIFS({P},"Réponse – intéressé",{E},"<>EXEMPLE*")+COUNTIFS({P},"RDV fixé",{E},"<>EXEMPLE*")+COUNTIFS({P},"Devis envoyé",{E},"<>EXEMPLE*")+COUNTIFS({P},"Client gagné",{E},"<>EXEMPLE*")', "0"),
 ("Clients gagnés", f'=COUNTIFS({P},"Client gagné",{E},"<>EXEMPLE*")', "0"),
 ("Taux de réponse positive", "=IF(B6=0,0,B7/B6)", "0.0%"),
 ("Taux de conversion (gagnés / contactés)", "=IF(B6=0,0,B8/B6)", "0.0%"),
 ("Désinscriptions (STOP)", f'=COUNTIFS({P},"Désinscrit (STOP)",{E},"<>EXEMPLE*")', "0"),
 ("Relances dues aujourd'hui ou en retard", f'=SUMPRODUCT((Prospects!$L$5:$L${4+N}<>"")*(Prospects!$L$5:$L${4+N}<=TODAY())*((Prospects!$N$5:$N${4+N}="Contacté")+(Prospects!$N$5:$N${4+N}="Relance 1")))', "0"),
]
for i, (k, f, nf) in enumerate(kpis, 5):
    ws.cell(row=i, column=1, value=k); ws.cell(row=i, column=2, value=f).number_format = nf
body(ws, 5, 4+len(kpis), 1, 2, wrap=False)
for i in range(5, 5+len(kpis)): ws.cell(row=i, column=2).font = Font(name=F, bold=True, size=11, color=NAVY)
ws.cell(row=12, column=3, value="Note : compte les prospects au statut « Contacté » ou « Relance 1 » dont la date de relance J+5 est atteinte.").font = Font(name=F, italic=True, size=9, color="555555")
r0 = 15
ws.cell(row=r0-1, column=1, value="Par statut").font = Font(name=F, bold=True, size=12, color=ORANGE)
ws.cell(row=r0, column=1, value="Statut"); ws.cell(row=r0, column=2, value="Nombre"); hdr(ws, r0, 2)
for i, s in enumerate(STATUTS, r0+1):
    ws.cell(row=i, column=1, value=s); ws.cell(row=i, column=2, value=f'=COUNTIFS({P},A{i},{E},"<>EXEMPLE*")')
body(ws, r0+1, r0+len(STATUTS), 1, 2, wrap=False)
r1 = r0+len(STATUTS)+3
ws.cell(row=r1-1, column=1, value="Par secteur").font = Font(name=F, bold=True, size=12, color=ORANGE)
for c, t in enumerate(["Secteur","Prospects","Réponses positives","Clients gagnés"], 1): ws.cell(row=r1, column=c, value=t)
hdr(ws, r1, 4)
for i, s in enumerate(SECTEURS, r1+1):
    ws.cell(row=i, column=1, value=s)
    ws.cell(row=i, column=2, value=f'=COUNTIF({S},A{i})-COUNTIFS({S},A{i},{E},"EXEMPLE*")')
    ws.cell(row=i, column=3, value=f'=COUNTIFS({S},A{i},{P},"Réponse – intéressé",{E},"<>EXEMPLE*")+COUNTIFS({S},A{i},{P},"RDV fixé",{E},"<>EXEMPLE*")+COUNTIFS({S},A{i},{P},"Devis envoyé",{E},"<>EXEMPLE*")+COUNTIFS({S},A{i},{P},"Client gagné",{E},"<>EXEMPLE*")')
    ws.cell(row=i, column=4, value=f'=COUNTIFS({S},A{i},{P},"Client gagné",{E},"<>EXEMPLE*")')
body(ws, r1+1, r1+len(SECTEURS), 1, 4, wrap=False)
widths(ws, [52, 14, 20, 16])

# ---------- 4. Ciblage ----------
ws = wb.create_sheet("Ciblage secteurs")
title(ws, "Ciblage par secteur – Abidjan", "Priorité 1 = à attaquer en premier.")
cols = ["Priorité","Secteur","Leurs problèmes informatiques","Votre offre clé","Accroche (objet d'email)","Décideur à viser"]
for i, c in enumerate(cols, 1): ws.cell(row=4, column=i, value=c)
hdr(ws, 4, len(cols))
data = [
 (1, SECTEURS[0], "Dossiers patients sensibles, pannes qui bloquent l'accueil et la caisse, peu ou pas de sauvegarde, virus/rançongiciels, réseau instable.", "Contrat de maintenance + sauvegarde + audit sécurité", "Vos dossiers patients sont-ils vraiment protégés ?", "Directeur / administrateur, médecin-chef"),
 (1, SECTEURS[1], "Salles informatiques à entretenir, gestion des notes et inscriptions sur papier ou Excel, site web absent ou daté, besoin de former le personnel.", "Maintenance parc + site/application de gestion scolaire + formation", "Rentrée sereine : un parc informatique qui fonctionne toute l'année", "Fondateur, directeur des études, économe"),
 (2, SECTEURS[2], "Confidentialité des dossiers clients, emails non sécurisés, pas de prestataire attitré, perte de temps en pannes.", "Audit sécurité + maintenance préventive + messagerie professionnelle", "La confidentialité de vos dossiers clients, côté informatique", "Associé gérant, expert-comptable, notaire"),
 (2, SECTEURS[3], "Wi-Fi clients défaillant, réservations hors ligne, site web peu visible, caisse/PMS en panne.", "Réseau Wi-Fi pro + site web avec réservation + maintenance", "Wi-Fi, réservations en ligne : ce que vos clients attendent", "Directeur / gérant, responsable exploitation"),
 (2, SECTEURS[4], "Pas de service informatique interne, stocks et ventes mal suivis, pas de présence en ligne, pannes coûteuses.", "Contrat de maintenance + application de gestion + site vitrine / e-commerce", "Un service informatique sans recruter", "Gérant, DAF"),
 (3, SECTEURS[5], "Exigences des bailleurs (sécurité, traçabilité), équipes mobiles, budget contraint, rapports à produire.", "Maintenance + sécurité + outils collaboratifs + formation", "Des outils informatiques fiables pour vos projets et vos bailleurs", "Coordonnateur, responsable administratif et financier"),
 (3, SECTEURS[6], "Équipes sur chantiers, plans et documents à partager, site vitrine pour vendre les biens.", "Site web vitrine + réseau + maintenance", "Montrez vos biens et projets en ligne, 24 h/24", "Directeur général, responsable commercial"),
]
for i, row in enumerate(data, 5):
    for j, v in enumerate(row, 1): ws.cell(row=i, column=j, value=v)
body(ws, 5, 4+len(data), 1, 6)
widths(ws, [9, 30, 50, 38, 42, 30])

# ---------- 5. Sources ----------
ws = wb.create_sheet("Sources")
title(ws, "Où trouver des prospects à Abidjan", "Notez toujours la source de chaque email dans l'onglet Prospects.")
cols = ["Source","Ce qu'on y trouve","Comment l'utiliser"]
for i, c in enumerate(cols, 1): ws.cell(row=4, column=i, value=c)
hdr(ws, 4, 3)
src = [
 ("Goafricaonline (goafricaonline.com)", "Annuaire d'entreprises de Côte d'Ivoire par secteur et ville : nom, téléphone, souvent site web et email.", "Filtrer par secteur + Abidjan ; vérifier l'email sur le site de l'entreprise."),
 ("Google Maps", "Cliniques, écoles, hôtels, cabinets par commune, avec site web et téléphone.", "Chercher « clinique Cocody », « école privée Yopougon »… puis ouvrir le site pour trouver la page Contact."),
 ("Site web de l'entreprise", "Page Contact / Mentions légales : adresse email officielle publiée.", "Source la plus fiable. Préférer contact@ / info@ / direction@."),
 ("LinkedIn", "Décideurs (directeurs, DAF, gérants) et pages entreprises.", "Identifier le bon interlocuteur ; demande de connexion avec message court en parallèle de l'email."),
 ("Facebook (pages pro)", "Beaucoup de PME ivoiriennes y publient email et téléphone.", "Rubrique « À propos ». Message privé possible si pas d'email."),
 ("Chambre de Commerce et d'Industrie (CCI-CI), CGECI", "Annuaires et listes de membres, événements d'affaires.", "Repérer les entreprises structurées ; participer aux rencontres B2B."),
 ("Recommandations clients", "Le meilleur taux de conversion.", "Demander à chaque client satisfait 2 contacts à recommander."),
 ("Salons et événements tech / business à Abidjan", "Contacts directs avec décideurs.", "Collecter les cartes de visite avec accord, puis email de suivi sous 48 h."),
]
for i, row in enumerate(src, 5):
    for j, v in enumerate(row, 1): ws.cell(row=i, column=j, value=v)
body(ws, 5, 4+len(src), 1, 3)
ws.cell(row=5+len(src)+1, column=1, value="À éviter : listes d'emails achetées, adresses personnelles (Gmail de particuliers), emails devinés. Risque légal et de blocage de votre domaine.").font = Font(name=F, bold=True, size=10, color="C00000")
widths(ws, [42, 60, 70])

# ---------- 6. Modèles emails ----------
ws = wb.create_sheet("Modèles emails")
title(ws, "Modèles d'emails de premier contact", "Remplacez les champs entre { }. Personnalisez la 1re phrase pour chaque entreprise : c'est elle qui fait répondre.")
cols = ["Secteur","Objet","Corps de l'email (signature incluse)"]
for i, c in enumerate(cols, 1): ws.cell(row=4, column=i, value=c)
hdr(ws, 4, 3)
def mail(intro, middle):
    return (f"Bonjour {{Madame / Monsieur NOM}},\n\n{intro}\n\n{middle}\n\n"
            "Je vous propose un échange de 15 minutes, au téléphone ou dans vos locaux, pour faire le point sur vos besoins. "
            "Le diagnostic et le devis sont gratuits et sans engagement.\n\n"
            "Seriez-vous disponible {jour proposé} ou {autre jour} ?\n\nBien cordialement,\n\n" + SIGN)
emails = [
 (SECTEURS[0], "{Nom clinique} : vos dossiers patients sont-ils vraiment protégés ?",
  mail("Je suis Wawa Rodolphe, fondateur d'Expressions Digitales, société informatique basée à Abidjan. En découvrant {Nom clinique}, j'ai pensé que la continuité de votre informatique (accueil, caisse, dossiers patients) était un enjeu quotidien pour vous.",
       "Dans un établissement de santé, une panne ou un virus peut bloquer l'accueil des patients et exposer des données sensibles. Nous accompagnons les structures de santé avec :\n• un contrat de maintenance préventive et des interventions rapides en cas de panne ;\n• des sauvegardes automatiques de vos données ;\n• un audit de sécurité de vos postes, de votre réseau et de vos accès.")),
 (SECTEURS[1], "{Nom école} : un parc informatique qui fonctionne toute l'année",
  mail("Je suis Wawa Rodolphe, fondateur d'Expressions Digitales, société de services et de formation informatique à Abidjan. Je me permets de vous contacter car {Nom école} accueille de nombreux élèves et utilise sans doute l'informatique au quotidien.",
       "Nous aidons les établissements scolaires à :\n• entretenir leurs salles informatiques et postes administratifs (maintenance préventive et corrective) ;\n• moderniser leur gestion (inscriptions, notes, paiements) avec une application ou un site web sur mesure ;\n• former leurs enseignants et leur personnel aux outils numériques.")),
 (SECTEURS[2], "La confidentialité des dossiers de {Nom cabinet}, côté informatique",
  mail("Je suis Wawa Rodolphe, fondateur d'Expressions Digitales, société informatique à Abidjan spécialisée en maintenance et sécurité informatique.",
       "Les cabinets comme le vôtre traitent des informations confidentielles : une messagerie piratée ou un ordinateur perdu peut avoir de lourdes conséquences. Nous proposons :\n• un audit de sécurité (postes, mots de passe, sauvegardes, messagerie) avec un rapport clair ;\n• une maintenance préventive pour éviter les pannes qui font perdre du temps facturable ;\n• la mise en place d'une messagerie professionnelle sécurisée.")),
 (SECTEURS[3], "{Nom établissement} : Wi-Fi, réservations en ligne, ce que vos clients attendent",
  mail("Je suis Wawa Rodolphe, fondateur d'Expressions Digitales, société informatique à Abidjan.",
       "Aujourd'hui, vos clients jugent un établissement aussi sur la qualité de son Wi-Fi et sur la facilité à réserver en ligne. Nous accompagnons les hôtels et restaurants avec :\n• l'installation et la sécurisation d'un réseau Wi-Fi professionnel ;\n• un site web moderne avec réservation en ligne ;\n• la maintenance de vos équipements (caisse, postes, logiciel de gestion).")),
 (SECTEURS[4], "Un service informatique pour {Nom entreprise}, sans recruter",
  mail("Je suis Wawa Rodolphe, fondateur d'Expressions Digitales, société informatique à Abidjan.",
       "Beaucoup de PME n'ont pas de service informatique interne et perdent du temps et de l'argent à chaque panne. Nous devenons votre service informatique externalisé :\n• contrat de maintenance mensuel (préventive + dépannage) ;\n• application de gestion (stocks, ventes, facturation) adaptée à votre activité ;\n• site vitrine ou boutique en ligne pour développer vos ventes.")),
 (SECTEURS[5], "{Nom ONG} : des outils informatiques fiables pour vos projets",
  mail("Je suis Wawa Rodolphe, fondateur d'Expressions Digitales, société de services et de formation informatique à Abidjan.",
       "Les organisations comme la vôtre doivent concilier budget maîtrisé, sécurité des données et exigences des partenaires. Nous proposons :\n• la maintenance et la sécurisation de vos équipements ;\n• la mise en place d'outils collaboratifs (messagerie, partage de documents) ;\n• des formations pratiques pour vos équipes.")),
 ("Générique (tous secteurs)", "{Nom entreprise} : votre informatique entre de bonnes mains",
  mail("Je suis Wawa Rodolphe, fondateur d'Expressions Digitales, société informatique basée à Abidjan.",
       "Nous accompagnons les entreprises ivoiriennes sur l'ensemble de leurs besoins informatiques :\n• maintenance préventive et corrective de vos ordinateurs, serveurs et réseaux ;\n• développement de sites web et d'applications sur mesure ;\n• sécurité informatique (audit, sauvegardes, protection contre les virus) ;\n• formation de vos équipes et intégration de l'intelligence artificielle.")),
]
for i, row in enumerate(emails, 5):
    for j, v in enumerate(row, 1): ws.cell(row=i, column=j, value=v)
    ws.row_dimensions[i].height = 420
body(ws, 5, 4+len(emails), 1, 3)
widths(ws, [26, 40, 100])

# ---------- 7. Relances ----------
ws = wb.create_sheet("Relances")
title(ws, "Relances et réponses types", "Une relance = courte, polie, avec une valeur ajoutée. Jamais plus de 2 relances sans réponse.")
for i, c in enumerate(["Situation","Objet","Message"], 1): ws.cell(row=4, column=i, value=c)
hdr(ws, 4, 3)
sig_short = "\n\nBien cordialement,\n\nWawa Rodolphe\nExpressions Digitales SARL – info@expressionsdigitales.com – Tél. : +225 01 71 34 13 89 / +225 07 14 10 77 70\nwww.expressionsdigitales.com | www.wawarodolphe.com\n\nVous ne souhaitez plus recevoir nos messages ? Répondez « STOP »."
rel = [
 ("Relance 1 – J+5 (pas de réponse)", "RE : {objet initial}",
  "Bonjour {Madame / Monsieur NOM},\n\nJe me permets de revenir vers vous suite à mon message de {jour}. Je sais que votre agenda est chargé.\n\n"
  "Pour vous donner une idée concrète, je peux réaliser gratuitement un mini-diagnostic de {votre site web / votre parc informatique} et vous envoyer 3 recommandations prioritaires, sans engagement.\n\nCela vous intéresserait-il ?" + sig_short),
 ("Relance 2 – J+12 (dernier message)", "Dernier message – {Nom entreprise}",
  "Bonjour {Madame / Monsieur NOM},\n\nSans retour de votre part, je ne vous relancerai plus après ce message.\n\n"
  "Si l'informatique devient un sujet pour {Nom entreprise} (panne, nouveau site, sécurité, formation), gardez simplement mes coordonnées : nous intervenons rapidement dans tout Abidjan.\n\nJe vous souhaite une excellente continuation." + sig_short),
 ("Réponse positive – fixer le RDV", "Rendez-vous – Expressions Digitales / {Nom entreprise}",
  "Bonjour {Madame / Monsieur NOM},\n\nMerci pour votre retour. Je vous propose de nous rencontrer :\n• {date 1} à {heure}\n• ou {date 2} à {heure}\n\n"
  "L'échange dure environ 30 minutes : je ferai le point sur votre installation et vos priorités, puis je vous enverrai une proposition chiffrée sous 48 h.\n\nQuel créneau vous convient le mieux ?" + sig_short),
 ("Réponse « pas maintenant »", "RE : {objet}",
  "Bonjour {Madame / Monsieur NOM},\n\nMerci pour votre réponse, c'est très clair. Me permettez-vous de reprendre contact dans {3 / 6} mois ?\n\nEn attendant, n'hésitez pas à m'appeler en cas de panne urgente : nous intervenons aussi ponctuellement, sans contrat." + sig_short),
 ("Demande de désinscription (STOP)", "Confirmation de désinscription",
  "Bonjour,\n\nC'est noté : vous ne recevrez plus de messages de notre part. Veuillez nous excuser pour le dérangement.\n\nCordialement,\nExpressions Digitales\n\n→ Passer immédiatement le statut à « Désinscrit (STOP) » dans l'onglet Prospects."),
 ("Après envoi du devis – J+3", "Votre proposition Expressions Digitales",
  "Bonjour {Madame / Monsieur NOM},\n\nAvez-vous pu consulter la proposition envoyée le {date} ? Je reste disponible pour l'ajuster à votre budget ou répondre à vos questions, par téléphone ou dans vos locaux." + sig_short),
]
for i, row in enumerate(rel, 5):
    for j, v in enumerate(row, 1): ws.cell(row=i, column=j, value=v)
    ws.row_dimensions[i].height = 230
body(ws, 5, 4+len(rel), 1, 3)
widths(ws, [32, 40, 100])

# ---------- 8. Offres ----------
ws = wb.create_sheet("Offres")
title(ws, "Offres packagées – Expressions Digitales", "Colonne « Prix à partir de (FCFA) » sur fond jaune : à compléter par vous. Laissée vide = « Sur devis gratuit ».")
cols = ["Offre","Pour qui","Contenu","Prix à partir de (FCFA)","Affichage dans les emails"]
for i, c in enumerate(cols, 1): ws.cell(row=4, column=i, value=c)
hdr(ws, 4, 5)
off = [
 ("Contrat Maintenance Sérénité", "PME, cliniques, écoles, cabinets", "Visite préventive mensuelle, dépannage prioritaire, mises à jour, antivirus, sauvegardes, rapport mensuel."),
 ("Dépannage à la demande", "Toute entreprise sans contrat", "Diagnostic et réparation ponctuels (matériel, logiciel, réseau), intervention sur site à Abidjan."),
 ("Site Vitrine Pro", "PME, hôtels, immobilier, cabinets", "Site responsive, nom de domaine, emails pro, référencement local Google, formulaire de contact."),
 ("Application sur mesure", "Écoles, commerces, cliniques", "Gestion (stocks, inscriptions, facturation, rendez-vous), accès web et mobile, formation des utilisateurs."),
 ("Audit Sécurité Express", "Cabinets, santé, ONG", "Analyse des postes, accès, sauvegardes, messagerie et site web ; rapport avec plan d'action priorisé."),
 ("Réseau & Wi-Fi Pro", "Hôtels, écoles, bureaux", "Étude, câblage, installation et sécurisation du réseau et du Wi-Fi clients/invités."),
 ("Formation & IA", "Toutes structures", "Formations bureautique, cybersécurité, outils numériques ; intégration d'outils d'IA au quotidien."),
]
for i, row in enumerate(off, 5):
    for j, v in enumerate(row, 1): ws.cell(row=i, column=j, value=v)
    ws.cell(row=i, column=5, value=f'=IF(D{i}="","Sur devis gratuit","À partir de "&FIXED(D{i},0)&" FCFA")')
body(ws, 5, 4+len(off), 1, 5)
for i in range(5, 5+len(off)):
    ws.cell(row=i, column=4).fill = PatternFill("solid", fgColor=YEL); ws.cell(row=i, column=4).number_format = "#,##0"
widths(ws, [28, 32, 70, 20, 30])

# ---------- 9. Délivrabilité ----------
ws = wb.create_sheet("Délivrabilité")
title(ws, "Liste de contrôle avant le premier envoi", "Colonne « Fait ? » : choisissez Oui / Non. Le score se calcule tout seul.")
cols = ["Étape","Pourquoi","Comment","Fait ?"]
for i, c in enumerate(cols, 1): ws.cell(row=4, column=i, value=c)
hdr(ws, 4, 4)
chk = [
 ("Enregistrement SPF sur expressionsdigitales.com", "Prouve que vos serveurs ont le droit d'envoyer pour votre domaine.", "Zone DNS chez votre hébergeur : enregistrement TXT fourni par votre fournisseur de messagerie (ex. v=spf1 include:… ~all)."),
 ("Signature DKIM activée", "Signe vos emails : indispensable pour Gmail, Outlook, Yahoo.", "Activer DKIM dans l'administration de la messagerie, puis ajouter l'enregistrement DNS fourni."),
 ("Enregistrement DMARC", "Protège votre domaine contre l'usurpation et améliore la confiance.", "TXT _dmarc : commencer par v=DMARC1; p=none; rua=mailto:info@expressionsdigitales.com"),
 ("Test de délivrabilité", "Vérifier le score avant de prospecter.", "Envoyer un email de test sur mail-tester.com et viser 9/10 ou plus."),
 ("Signature complète", "Crédibilité et obligation d'identification de l'expéditeur.", "Nom, fonction, société, téléphones, email, sites web (déjà inclus dans les modèles)."),
 ("Mention de désinscription", "Obligation légale et réduit les signalements en spam.", "Déjà incluse dans tous les modèles (« Répondez STOP »)."),
 ("Montée en charge progressive", "Un nouveau domaine qui envoie beaucoup d'un coup est bloqué.", "10–15/jour en semaine 1, puis +10 par semaine. Max 40–50/jour depuis une boîte classique."),
 ("Emails texte, peu de liens, pas de pièce jointe", "Les filtres anti-spam pénalisent images, liens multiples et PJ au 1er contact.", "1 lien maximum (votre site). Envoyer la plaquette PDF seulement après une réponse."),
 ("Fiche Google Business Profile", "Le prospect vous cherchera sur Google après votre email.", "Créer la fiche « Expressions Digitales » à Abidjan, avec horaires, photos, site et avis clients."),
 ("Page LinkedIn de l'entreprise", "Preuve de sérieux pour les décideurs.", "Créer la page, ajouter logo, services, et y relier votre profil personnel."),
]
for i, row in enumerate(chk, 5):
    for j, v in enumerate(row, 1): ws.cell(row=i, column=j, value=v)
    ws.cell(row=i, column=4, value="Non")
body(ws, 5, 4+len(chk), 1, 4)
d = DataValidation(type="list", formula1='"Oui,Non"', allow_blank=False); ws.add_data_validation(d); d.add(f"D5:D{4+len(chk)}")
for i in range(5, 5+len(chk)):
    ws.cell(row=i, column=4).fill = PatternFill("solid", fgColor=YEL)
    ws.cell(row=i, column=4).alignment = Alignment(horizontal="center", vertical="top")
ws.conditional_formatting.add(f"D5:D{4+len(chk)}", FormulaRule(formula=['$D5="Oui"'], fill=PatternFill("solid", fgColor="C6EFCE")))
rs = 6+len(chk)
ws.cell(row=rs, column=3, value="Score de préparation").font = Font(name=F, bold=True, size=11, color=NAVY)
ws.cell(row=rs, column=4, value=f'=COUNTIF(D5:D{4+len(chk)},"Oui")/{len(chk)}').number_format = "0%"
ws.cell(row=rs, column=4).font = Font(name=F, bold=True, size=12, color=NAVY)
ws.cell(row=rs+1, column=3, value="Objectif : 100 % avant le premier envoi.").font = Font(name=F, italic=True, size=9, color="555555")
widths(ws, [40, 50, 70, 10])

wb.move_sheet("Listes", offset=10)
out = "/home/user/projet/prospection/Kit_Prospection_Expressions_Digitales.xlsx"
wb.save(out); print(out)
