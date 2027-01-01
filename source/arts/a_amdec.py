# -*- coding: utf-8 -*-
"""Article: keeping a maintenance FMECA up to date from work orders. Strategy keywords 1 and 2 (pillar article).

Worked example (fictional): one pump watched for 24 months, downtime ignored. Measured MTBF = 24 / failures.
90 % range of the true MTBF (chi-square, see a_mtbf.py): 4 failures 2.6 to 17.6 months, 1 failure 5.1 to 468 months.
No failure over 3 x the entered MTBF has a probability of exp(-3) = 5 %.
Product claims: the dynamic FMECA and work order review module pages.
"""
N = '\u00a0'

FR = dict(
 slug='mettre-a-jour-amdec-maintenance',
 meta_title="Mettre à jour une AMDEC maintenance avec les OT · Summit RMS",
 meta_desc="Mettre à jour une AMDEC maintenance avec les ordres de travail : rattacher les pannes, mesurer le MTBF par mode, trier les écarts et décider, en 5 étapes.",
 eyebrow="Article · AMDEC",
 h1="Mettre à jour son AMDEC maintenance à partir des ordres de travail",
 lead="Une AMDEC est juste le jour de l'atelier. Ensuite l'équipement continue de tomber en panne, le plan de maintenance change, et le fichier reste le même. Vos ordres de travail contiennent déjà de quoi la corriger. Voici comment faire en cinq étapes, sans tout recoter.",
 toc="Sommaire",
 body=[
  ('h2', 'vieillir', "Pourquoi une AMDEC vieillit"),
  ('p', "Dans une AMDEC maintenance, trois notes font la criticité d'un mode de défaillance : la gravité, l'occurrence et la détection. L'atelier les fixe à dire d'expert, faute de mieux. Elles ne vieillissent pas au même rythme."),
  ('table', ["Note", "Ce qui la fait changer", "Où le lire"],
   [["Gravité", "Une modification de l'équipement, du procédé ou des secours", "Dossiers de modification"],
    ["Occurrence", "Les pannes réelles", "Ordres de travail"],
    ["Détection", "Une inspection ou une surveillance ajoutée, ou arrêtée", "Plan de maintenance"]],
   "Les trois notes d'une AMDEC maintenance et ce qui les fait évoluer.", ()),
  ('p', "L'occurrence est donc la première à devenir fausse, et la seule que l'historique des pannes corrige directement. L'autre dérive est plus discrète : des modes apparaissent sur le terrain sans jamais entrer dans l'analyse."),

  ('h2', 'etape-1', "Étape 1 : choisir les équipements à reprendre"),
  ('p', "Ne reprenez pas tout. Commencez par cinq à dix équipements : ceux dont l'arrêt coûte le plus, et ceux qui reviennent le plus souvent dans les ordres de travail. Mieux vaut dix AMDEC à jour que cent que personne n'ouvre."),

  ('h2', 'etape-2', "Étape 2 : rattacher chaque panne à un mode"),
  ('p', "Prenez les ordres de travail correctifs des 12 à 24 derniers mois et rangez chacun dans l'un de ces trois cas :"),
  ('ul', [
   "**Le mode existe dans l'AMDEC.** Rattachez-lui la panne.",
   "**Le mode n'existe pas.** Ajoutez-le, avec sa cause et son effet. C'est déjà une mise à jour, et souvent la plus utile.",
   "**Ce n'est pas une panne.** Réglage, amélioration, demande de confort : écartez-le, il fausserait la mesure.",
  ]),
  ('p', "Ce tri est long la première fois, parce que le mode est rarement saisi à la clôture. Une [liste courte de codes de défaillance](art:codes) l'allège pour la suite."),

  ('h2', 'etape-3', "Étape 3 : mesurer le MTBF de chaque mode"),
  ('p', "Le MTBF d'un mode est le temps de fonctionnement observé, divisé par le nombre de pannes rattachées à ce mode :"),
  ('formula', "MTBF du mode = temps de fonctionnement ÷ pannes du mode"),
  ('p', "Comparez-le au MTBF que suppose l'AMDEC. Si votre grille n'exprime pas l'occurrence en MTBF, traduisez chaque échelon en durée, par exemple « une fois tous les deux ans ». Voici une pompe suivie pendant 24 mois, arrêts négligés pour garder des chiffres ronds :"),
  ('table', ["Mode", "Saisi", "Pannes", "Mesuré", "Écart"],
   [["Usure du roulement", "24", "4", "6", "×" + N + "4"],
    ["Fuite de la garniture", "12", "2", "12", "aucun"],
    ["Colmatage de la crépine", "12", "3", "8", "×" + N + "1,5"],
    ["Rupture de l'accouplement", "6", "1", "24", "×" + N + "4"]],
   "Pompe fictive, 24 mois d'historique. MTBF saisi et mesuré en mois ; l'écart est leur rapport, dans un sens ou dans l'autre.", (1, 2, 3, 4)),

  ('h2', 'etape-4', "Étape 4 : garder les écarts qui veulent dire quelque chose"),
  ('p', "Deux filtres suffisent : un écart d'un facteur 2 ou plus, et au moins trois pannes. Il reste ici un seul mode, l'usure du roulement."),
  ('p', "L'accouplement affiche le même écart, mais sur une seule panne. Une panne en 24 mois reste compatible avec un MTBF de 5 mois comme de près de 40 ans : les 6 mois de l'atelier ne sont pas contredits. Pour le roulement, quatre pannes placent le MTBF entre 3 et 18 mois, à 90 % de confiance, et les 24 mois saisis sont en dehors. L'article sur le [calcul du MTBF](art:mtbf) donne la formule de cette plage."),
  ('p', "Et un mode sans aucune panne ? Il faut l'avoir observé environ trois fois le MTBF saisi avant de juger l'atelier pessimiste. Vérifiez aussi que ce n'est pas le préventif en place qui évite la panne : espacer la visite ferait alors revenir le problème."),

  ('h2', 'etape-5', "Étape 5 : décider, mode par mode"),
  ('p', "Un écart confirmé demande une décision, prise par l'ingénieur fiabilité avec ceux qui réparent. Il y en a trois possibles :"),
  ('ul', [
   "**Réviser l'occurrence.** Sur une grille d'exemple à cinq échelons, celle du roulement passe de 2 à 4. Avec une gravité de 4 et une détection de 3, la criticité passe de 24 à 48.",
   "**Agir sur la cause.** Graissage, alignement, choix du roulement : une action qui vise ce mode, avec sa date de mise en place. Vous saurez ensuite si les pannes ont baissé.",
   "**Ne rien changer, et l'écrire.** Une série de pannes due à un lot de pièces défectueux ne justifie pas de recoter. Notez la raison et la date.",
  ]),
  ('p', "Réviser la note ne dispense pas d'agir : l'AMDEC devient juste, mais la pompe casse toujours aussi souvent."),

  ('h2', 'rythme', "Un rythme qui tient dans la durée"),
  ('ul', [
   "**Chaque semaine.** Rattacher les nouvelles pannes à leur mode, tant que les techniciens s'en souviennent.",
   "**Chaque mois.** Passer en revue les modes dont l'écart atteint un facteur 2.",
   "**À chaque modification.** Revoir la gravité et la détection de l'équipement concerné.",
   "**Une fois par an.** Relire en entier l'AMDEC des équipements critiques, modes ajoutés compris.",
  ]),

  ('box', 'summit-rms', "Avec Summit RMS", [
   "Chaque panne de vos ordres de travail passe par une file « à analyser », où vous la rattachez à un mode de défaillance. Un mode absent de l'AMDEC se crée depuis cette file. Summit RMS compare ensuite le MTBF mesuré de chaque mode au MTBF saisi, et réunit les écarts d'un facteur 2 ou plus dans une fenêtre dédiée. Sous 3 pannes, la mesure s'affiche en retrait.",
   "La cotation ne change jamais toute seule. Vous décidez depuis le mode : réviser la cotation, créer une action ou ajuster le plan de maintenance. Les données viennent d'un import de votre GMAO ou d'une saisie manuelle.",
  ], ("Découvrir l'AMDEC dynamique", 'amdec')),
 ],
 faq_h2="Questions fréquentes",
 faq=[
  ("À quelle fréquence faut-il mettre à jour une AMDEC maintenance ?",
   "Au fil des pannes pour l'occurrence, à chaque modification pour la gravité et la détection, avec une relecture complète par an pour les équipements critiques. Attendre cinq ans oblige à tout reprendre d'un coup."),
  ("Qu'est-ce qu'une AMDEC dynamique ?",
   "Une AMDEC reliée à l'historique des pannes. Chaque mode de défaillance affiche le MTBF mesuré à côté de celui que l'atelier a supposé. L'analyse reste la vôtre, mais vous voyez où elle ne correspond plus au terrain."),
  ("AMDEC maintenance ou AMDEC produit : est-ce la même chose ?",
   "La méthode est proche, l'objet diffère. L'AMDEC maintenance, ou AMDEC moyens, porte sur les défaillances des équipements en service. L'AMDEC produit se mène en conception. Cet article traite la première."),
 ],
 cta_h2="Voyez vos modes de défaillance face à vos pannes réelles",
 cta_p="En 30 minutes, nous vous montrons une AMDEC dynamique sur un parc fictif de 112 équipements, puis nous regardons ce que donnerait un pilote sur vos données.",
)

EN = dict(
 slug='keep-maintenance-fmeca-up-to-date',
 meta_title="Keep your maintenance FMECA up to date · Summit RMS",
 meta_desc="Update a maintenance FMECA from work orders: link failures to modes, measure MTBF by mode, sort the gaps and decide. Five steps, with an example.",
 eyebrow="Article · FMECA",
 h1="How to keep your maintenance FMECA up to date with work orders",
 lead="An FMECA is right on the day of the workshop. After that the asset keeps failing, the maintenance plan changes, and the file stays the same. Your work orders already hold what you need to correct it. Here is how to do it in five steps, without rating everything again.",
 toc="Contents",
 body=[
  ('h2', 'ageing', "Why an FMECA goes out of date"),
  ('p', "In a maintenance FMECA, three ratings make up the criticality of a failure mode: severity, occurrence and detection. The workshop sets them by expert judgment, for lack of anything better. They do not age at the same pace."),
  ('table', ["Rating", "What changes it", "Where to read it"],
   [["Severity", "A change to the asset, the process or the backup", "Modification files"],
    ["Occurrence", "Actual failures", "Work orders"],
    ["Detection", "An inspection or monitoring added, or stopped", "Maintenance plan"]],
   "The three ratings of a maintenance FMECA and what makes them change.", ()),
  ('p', "So occurrence is the first to become wrong, and the only one that failure history corrects directly. The other drift is harder to see: new modes appear in the field and never make it into the analysis."),

  ('h2', 'step-1', "Step 1: choose the assets to start with"),
  ('p', "Don't redo everything. Start with five to ten assets: those that cost the most when they stop, and those that come up most often in work orders. Ten FMECAs kept up to date are worth more than a hundred that nobody opens."),

  ('h2', 'step-2', "Step 2: link each failure to a mode"),
  ('p', "Take the corrective work orders of the last 12 to 24 months and sort each one into one of these three cases:"),
  ('ul', [
   "**The mode exists in the FMECA.** Link the failure to it.",
   "**The mode does not exist.** Add it, with its cause and effect. That is already an update, and often the most useful one.",
   "**It is not a failure.** An adjustment, an improvement, a nice-to-have request: leave it out, it would distort the measurement.",
  ]),
  ('p', "This takes time the first time round, because the mode is rarely recorded at closure. A [short list of failure codes](art:codes) makes it lighter from then on."),

  ('h2', 'step-3', "Step 3: measure the MTBF of each mode"),
  ('p', "The MTBF of a mode is the operating time observed, divided by the number of failures linked to that mode:"),
  ('formula', "MTBF of the mode = operating time ÷ failures of the mode"),
  ('p', "Compare it with the MTBF the FMECA assumes. If your rating scale does not express occurrence as an MTBF, translate each level into a duration, such as \"once every two years\". Here is one pump watched for 24 months, with downtime ignored to keep round figures:"),
  ('table', ["Mode", "Entered", "Failures", "Measured", "Gap"],
   [["Bearing wear", "24", "4", "6", "4×"],
    ["Seal leak", "12", "2", "12", "none"],
    ["Strainer clogging", "12", "3", "8", "1.5×"],
    ["Coupling break", "6", "1", "24", "4×"]],
   "Fictional pump, 24 months of history. Entered and measured MTBF in months; the gap is their ratio, in either direction.", (1, 2, 3, 4)),

  ('h2', 'step-4', "Step 4: keep the gaps that mean something"),
  ('p', "Two filters are enough: a gap of 2× or more, and at least three failures. Only one mode is left here, bearing wear."),
  ('p', "The coupling shows the same gap, but on a single failure. One failure in 24 months is compatible with an MTBF of 5 months as well as nearly 40 years, so it does not contradict the workshop's 6 months. For the bearing, four failures put the MTBF between 3 and 18 months, with 90% confidence, and the 24 months entered fall outside. The article on [calculating MTBF](art:mtbf) gives the formula for this range."),
  ('p', "What about a mode with no failure at all? You need to have watched it for about three times the entered MTBF before calling the workshop pessimistic. Also check that the preventive work in place is not what prevents the failure: spacing out the visit would then bring the problem back."),

  ('h2', 'step-5', "Step 5: decide, mode by mode"),
  ('p', "A confirmed gap needs a decision, taken by the reliability engineer with the people who do the repairs. There are three options:"),
  ('ul', [
   "**Revise the occurrence.** On an example scale with five levels, the bearing goes from 2 to 4. With a severity of 4 and a detection of 3, criticality goes from 24 to 48.",
   "**Act on the cause.** Lubrication, alignment, bearing selection: an action aimed at this mode, with its start date. You will then know whether failures went down.",
   "**Change nothing, and write it down.** A run of failures caused by a faulty batch of parts does not justify a new rating. Record the reason and the date.",
  ]),
  ('p', "Revising the rating does not replace acting: the FMECA becomes right, but the pump still fails just as often."),

  ('h2', 'pace', "A pace you can keep"),
  ('ul', [
   "**Every week.** Link new failures to their mode, while the technicians still remember them.",
   "**Every month.** Go through the modes whose gap reaches 2×.",
   "**After every modification.** Review severity and detection for the asset concerned.",
   "**Once a year.** Read through the whole FMECA of your critical assets, including the modes added.",
  ]),

  ('box', 'summit-rms', "With Summit RMS", [
   "Each failure from your work orders goes through a \"to review\" queue, where you link it to a failure mode. A mode missing from the FMECA can be created from that queue. Summit RMS then compares the measured MTBF of each mode with the entered MTBF, and gathers the gaps of 2× or more in a dedicated window. Below 3 failures, the measurement is shown dimmed.",
   "The rating never changes on its own. You decide from the mode: revise the rating, create an action or adjust the maintenance plan. The data comes from an import from your CMMS or from manual entry.",
  ], ("See the dynamic FMECA", 'amdec')),
 ],
 faq_h2="FAQ",
 faq=[
  ("How often should a maintenance FMECA be updated?",
   "As failures come in for occurrence, after every modification for severity and detection, with a full read-through once a year for critical assets. Waiting five years means redoing everything at once."),
  ("What is a dynamic FMECA?",
   "An FMECA connected to failure history. Each failure mode shows the measured MTBF next to the one the workshop assumed. The analysis remains yours, but you can see where it no longer matches the field."),
  ("Is a maintenance FMECA the same as a product FMECA?",
   "The method is similar, the subject is not. A maintenance FMECA, also called a machinery FMECA, covers the failures of assets in service. A product FMECA is done at the design stage. This article covers the first."),
 ],
 cta_h2="See your failure modes next to your actual failures",
 cta_p="In 30 minutes, we show you a dynamic FMECA on a fictional fleet of 112 assets, then look at what a pilot on your data would involve.",
)
