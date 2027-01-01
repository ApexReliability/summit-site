# -*- coding: utf-8 -*-
"""Article: failure codes in the CMMS. Strategy keyword 3.

Worked example (fictional): 60 corrective work orders on one pump family over 12 months.
21 + 14 + 11 + 6 + 4 + 4 = 60. Share 35, 23.3, 18.3, 10, 6.7, 6.7 %; cumulative 35, 58.3, 76.7, 86.7, 93.3, 100 %.
Five to ten codes per family and the 10 % limit on "not in the list" are rules of thumb, and the text says so.
Product claims: the work order review module page.
"""
N = '\u00a0'

FR = dict(
 slug='codes-de-defaillance-gmao',
 meta_title="Codes de défaillance GMAO : combien, lesquels · Summit RMS",
 meta_desc="Construire une liste de codes de défaillance que les techniciens remplissent : mode, cause ou symptôme, combien de codes, comment les nommer et les suivre.",
 eyebrow="Article · Ordres de travail",
 h1="Codes de défaillance dans la GMAO : combien, et lesquels ?",
 lead="Une liste de 150 codes finit souvent sur « Autre ». Une liste courte, propre à chaque famille d'équipements et écrite avec les mots de l'AMDEC, montre en quelques mois quel mode de défaillance revient. Voici comment la construire et la garder utile.",
 toc="Sommaire",
 body=[
  ('h2', 'autre', "Pourquoi « Autre » l'emporte"),
  ('p', "Le technicien clôture son ordre de travail en fin d'intervention, souvent sur un téléphone, avec le suivant qui attend. Devant une longue liste où « fuite », « défaut mécanique » et « joint HS » pourraient tous convenir, il prend le premier choix acceptable. Ce n'est pas un manque de sérieux : la liste lui demande plus de temps qu'elle ne lui en rend."),
  ('p', "Le résultat se voit un an plus tard. L'historique dit combien de pannes ont eu lieu, pas ce qui a lâché, et chaque analyse recommence par la lecture des ordres de travail un par un."),

  ('h2', 'quatre', "Symptôme, mode, cause, action : quatre questions à séparer"),
  ('p', "La plupart des listes difficiles à remplir mélangent quatre informations, que des personnes différentes connaissent à des moments différents :"),
  ('table', ["Information", "Exemple sur une pompe", "Qui le sait, et quand"],
   [["Symptôme : que voit-on ?", "Flaque sous la pompe", "L'opérateur, à la demande"],
    ["Mode : qu'est-ce qui a lâché ?", "Fuite de la garniture", "Le technicien, à la clôture"],
    ["Cause : pourquoi ?", "Marche à sec", "L'ingénieur fiabilité, après analyse"],
    ["Action : qu'a-t-on fait ?", "Garniture remplacée", "Le technicien, à la clôture"]],
   "Une même panne, quatre informations.", ()),
  ('p', "Le code de défaillance à saisir est le mode. C'est ce que le technicien a sous les yeux, et c'est la ligne de l'[AMDEC maintenance](amdec) à laquelle la panne se rattache. Exiger la cause à la clôture, c'est demander une hypothèse à chaud."),

  ('h2', 'combien', "Combien de codes ?"),
  ('p', "Visez cinq à dix codes par famille d'équipements : pompes, convoyeurs, compresseurs. C'est un ordre de grandeur, pas une norme. Le vrai test est que la liste tienne sur un écran de téléphone, sans défiler."),
  ('p', "Ce nombre dépend surtout de la façon dont votre arborescence d'équipements est construite. Si l'ordre de travail s'ouvre sur la pompe entière, la liste doit couvrir la garniture, le roulement, l'accouplement et le moteur. S'il s'ouvre sur le composant, l'équipement saisi dit déjà où est la panne, et trois ou quatre codes par composant peuvent suffire. Regardez donc à quel niveau vos ordres de travail sont ouverts avant de compter les codes."),
  ('p', "Le site peut avoir 150 codes au total sans gêner personne, à condition que le technicien qui clôture sur une pompe ne voie que ceux des pompes."),

  ('h2', 'construire', "Construire la liste à partir de vos ordres de travail"),
  ('ul', [
   "**Prenez une seule famille.** Celle qui génère le plus de correctif, pour voir le résultat vite.",
   "**Lisez 12 mois d'ordres de travail correctifs.** Classez-les par ce qui a lâché, avec un technicien qui connaît ces machines.",
   "**Gardez les modes qui reviennent.** Arrêtez-vous quand ils couvrent environ neuf pannes sur dix.",
   "**Reprenez les mots de l'AMDEC.** Si elle dit « usure du roulement », le code aussi. Sinon, il faudra traduire à chaque analyse.",
  ]),
  ('p', "Exemple sur 60 pannes d'une famille de pompes :"),
  ('table', ["Mode de défaillance", "Pannes", "Part", "Cumul"],
   [["Fuite de la garniture", "21", "35" + N + "%", "35" + N + "%"],
    ["Usure du roulement", "14", "23" + N + "%", "58" + N + "%"],
    ["Colmatage de la crépine", "11", "18" + N + "%", "77" + N + "%"],
    ["Rupture de l'accouplement", "6", "10" + N + "%", "87" + N + "%"],
    ["Moteur grillé", "4", "7" + N + "%", "93" + N + "%"],
    ["Quatre modes vus une fois", "4", "7" + N + "%", "100" + N + "%"]],
   "Exemple fictif, 12 mois d'historique.", (1, 2, 3)),
  ('p', "Cinq codes couvrent 93 % des pannes. Les autres vont dans un sixième choix, « Mode absent de la liste », avec une phrase obligatoire. Il remplace « Autre » et change tout : c'est cette phrase qui vous dira quel code ajouter."),

  ('h2', 'nommer', "Des libellés qui se choisissent sans réfléchir"),
  ('p', "Un bon libellé nomme une pièce et ce qui lui est arrivé :"),
  ('table', ["À éviter", "Préférer", "Pourquoi"],
   [["Problème mécanique", "Usure du roulement", "Couvre tout, donc ne dit rien"],
    ["Fuite", "Fuite de la garniture", "Une fuite de bride ne se traite pas pareil"],
    ["Roulement changé", "Usure du roulement", "C'est l'action, pas le mode"],
    ["Erreur de montage", "Désalignement", "C'est une cause, et elle désigne un coupable"]],
   "Exemples pour une famille de pompes.", ()),

  ('h2', 'cloture', "Ce qu'il faut à la clôture, et rien de plus"),
  ('ul', [
   "**L'équipement, au bon niveau.** La pompe ou son composant, pas la ligne entière.",
   "**La date de la panne et la durée d'arrêt.** Sans elles, pas de [MTBF](art:mtbf).",
   "**Le mode de défaillance.** Un choix dans la liste courte.",
   "**Une phrase.** Ce qui a été trouvé au démontage, avec les mots du technicien.",
  ]),
  ('p', "Votre GMAO ne permet pas d'ajouter une liste par famille, ou vous ne voulez pas toucher à la clôture ? L'ingénieur fiabilité peut attribuer le mode lui-même, lors d'une revue hebdomadaire des ordres de travail clôturés. La phrase du technicien suffit le plus souvent, et un échange règle les cas douteux tant que le souvenir est frais."),

  ('h2', 'suivre', "Vérifier que la liste sert"),
  ('p', "Trois chiffres à regarder chaque trimestre, avec des seuils à ajuster chez vous :"),
  ('ul', [
   "**La part des pannes avec un mode.** Si elle baisse, la saisie est trop lourde ou personne n'utilise le résultat.",
   "**La part de « Mode absent de la liste ».** Au-delà de 10 %, lisez les phrases : il manque un code.",
   "**Les codes jamais utilisés.** Après un an sans panne, retirez-les de la liste de saisie. Le mode reste dans l'AMDEC.",
  ]),
  ('p', "Montrez ensuite le résultat à ceux qui saisissent : le classement des modes affiché à l'atelier, et l'action décidée sur le premier. C'est la meilleure raison de bien choisir le code suivant. L'étape d'après consiste à [mettre à jour l'AMDEC](art:amdec) avec ces pannes."),

  ('box', 'summit-rms', "Avec Summit RMS", [
   "Vos techniciens clôturent comme aujourd'hui. Les pannes de vos ordres de travail arrivent dans une file « à analyser », et vous rattachez chacune à un mode de défaillance de l'AMDEC de l'équipement. La liste proposée est donc déjà courte et propre à la machine. Si le mode manque, vous le créez depuis la file.",
   "Les ordres de travail arrivent par import de fichier ou par un connecteur, et chaque champ peut aussi se saisir à la main. Une panne saisie sur un composant compte pour son équipement parent.",
  ], ("Découvrir la revue des ordres de travail", 'revue')),
 ],
 faq_h2="Questions fréquentes",
 faq=[
  ("Faut-il rendre le code de défaillance obligatoire ?",
   "Seulement si la liste est courte et contient « Mode absent de la liste ». Un champ obligatoire sur une longue liste produit des codes faux, plus gênants qu'un champ vide parce qu'ils ne se voient pas."),
  ("Que faire de l'historique sans codes ?",
   "Ne recodez pas dix ans d'ordres de travail. Reprenez les 12 derniers mois des équipements critiques : cela suffit pour construire la liste et voir les premiers modes récurrents."),
  ("Faut-il partir de la norme ISO 14224 ?",
   "Elle est utile pour sa logique : des familles d'équipements, puis des modes et des causes séparés. Mais elle a été écrite pour le pétrole, la pétrochimie et le gaz naturel. Prenez sa structure, et tirez vos codes de vos propres pannes."),
 ],
 cta_h2="Voyez vos ordres de travail rangés par mode de défaillance",
 cta_p="En 30 minutes, nous vous montrons la revue des ordres de travail sur un parc fictif de 112 équipements, puis nous regardons ce que donnerait un pilote sur vos données.",
)

EN = dict(
 slug='cmms-failure-codes',
 meta_title="CMMS failure codes: how many, which ones · Summit RMS",
 meta_desc="Build a list of failure codes that technicians actually fill in: mode, cause or symptom, how many codes you need, how to name them and how to keep track.",
 eyebrow="Article · Work orders",
 h1="Failure codes in the CMMS: how many, and which ones?",
 lead="A list of 150 codes often ends up on \"Other\". A short list, specific to each asset family and written in the words of the FMECA, shows within a few months which failure mode keeps coming back. Here is how to build it and keep it useful.",
 toc="Contents",
 body=[
  ('h2', 'other', "Why \"Other\" wins"),
  ('p', "The technician closes the work order at the end of the job, often on a phone, with the next one waiting. Faced with a long list where \"leak\", \"mechanical fault\" and \"bad seal\" could all fit, they take the first acceptable choice. It is not carelessness: the list costs them more time than it gives back."),
  ('p', "The result shows a year later. The history says how many failures there were, not what failed, and every analysis starts again by reading work orders one by one."),

  ('h2', 'four', "Symptom, mode, cause, action: four separate questions"),
  ('p', "Most lists that are hard to fill in mix four pieces of information, known by different people at different times:"),
  ('table', ["Information", "Example on a pump", "Who knows, and when"],
   [["Symptom: what do we see?", "Puddle under the pump", "The operator, when reporting"],
    ["Mode: what failed?", "Seal leak", "The technician, at closure"],
    ["Cause: why?", "Dry running", "The reliability engineer, after analysis"],
    ["Action: what was done?", "Seal replaced", "The technician, at closure"]],
   "One failure, four pieces of information.", ()),
  ('p', "The failure code to record is the mode. It is what the technician has in front of them, and it is the line of the [maintenance FMECA](amdec) the failure belongs to. Requiring the cause at closure means asking for a guess on the spot."),

  ('h2', 'how-many', "How many codes?"),
  ('p', "Aim for five to ten codes per asset family: pumps, conveyors, compressors. This is a rule of thumb, not a standard. The real test is that the list fits on a phone screen without scrolling."),
  ('p', "The number depends mostly on how your asset structure is built. If the work order is opened on the whole pump, the list has to cover the seal, the bearing, the coupling and the motor. If it is opened on the component, the asset recorded already says where the failure is, and three or four codes per component can be enough. So check the level at which your work orders are opened before you count codes."),
  ('p', "The site can have 150 codes in total without bothering anyone, as long as the technician closing a job on a pump only sees the pump codes."),

  ('h2', 'build', "Build the list from your work orders"),
  ('ul', [
   "**Take a single family.** The one with the most corrective work, to see results quickly.",
   "**Read 12 months of corrective work orders.** Sort them by what failed, with a technician who knows these machines.",
   "**Keep the modes that come back.** Stop when they cover about nine failures in ten.",
   "**Use the words of the FMECA.** If it says \"bearing wear\", so does the code. Otherwise every analysis starts with a translation.",
  ]),
  ('p', "An example with 60 failures on one pump family:"),
  ('table', ["Failure mode", "Failures", "Share", "Total"],
   [["Seal leak", "21", "35%", "35%"],
    ["Bearing wear", "14", "23%", "58%"],
    ["Strainer clogging", "11", "18%", "77%"],
    ["Coupling break", "6", "10%", "87%"],
    ["Motor burnt out", "4", "7%", "93%"],
    ["Four modes seen once", "4", "7%", "100%"]],
   "Fictional example, 12 months of history. Total: running total of the shares.", (1, 2, 3)),
  ('p', "Five codes cover 93% of the failures. The others go into a sixth choice, \"Mode not in the list\", with a mandatory sentence. It replaces \"Other\" and makes all the difference: that sentence tells you which code to add."),

  ('h2', 'naming', "Labels people can pick without thinking"),
  ('p', "A good label names a part and what happened to it:"),
  ('table', ["Avoid", "Prefer", "Why"],
   [["Mechanical problem", "Bearing wear", "Covers everything, so says nothing"],
    ["Leak", "Seal leak", "A flange leak is not handled the same way"],
    ["Bearing changed", "Bearing wear", "That is the action, not the mode"],
    ["Fitting error", "Misalignment", "That is a cause, and it points at a culprit"]],
   "Examples for a pump family.", ()),

  ('h2', 'closure', "What you need at closure, and nothing more"),
  ('ul', [
   "**The asset, at the right level.** The pump or its component, not the whole line.",
   "**The failure date and the downtime.** Without them, there is no [MTBF](art:mtbf).",
   "**The failure mode.** One choice in the short list.",
   "**One sentence.** What was found on opening the machine, in the technician's words.",
  ]),
  ('p', "Your CMMS can't hold one list per family, or you don't want to change the way jobs are closed? The reliability engineer can assign the mode, in a weekly review of closed work orders. The technician's sentence is enough most of the time, and a quick chat settles the doubtful cases while memories are fresh."),

  ('h2', 'follow', "Check that the list is working"),
  ('p', "Three figures to look at every quarter, with limits to adjust on your site:"),
  ('ul', [
   "**The share of failures with a mode.** If it drops, recording takes too long or nobody uses the result.",
   "**The share of \"Mode not in the list\".** Above 10%, read the sentences: a code is missing.",
   "**The codes never used.** After a year without a failure, remove them from the closure list. The mode stays in the FMECA.",
  ]),
  ('p', "Then show the result to the people who record it: the ranking of modes posted in the workshop, and the action decided on the first one. It is the best reason to choose the next code carefully. The step after that is to [update the FMECA](art:amdec) with these failures."),

  ('box', 'summit-rms', "With Summit RMS", [
   "Your technicians close work orders the way they do today. Failures from your work orders arrive in a \"to review\" queue, and you link each one to a failure mode in the asset's FMECA. So the list on offer is already short and specific to the machine. If the mode is missing, you create it from the queue.",
   "Work orders come in by file import or through a connector, and every field can also be entered by hand. A failure logged on a component counts for its parent asset.",
  ], ("See work order review", 'revue')),
 ],
 faq_h2="FAQ",
 faq=[
  ("Should the failure code be mandatory?",
   "Only if the list is short and includes \"Mode not in the list\". A mandatory field on a long list produces wrong codes, which do more harm than an empty field because nobody can spot them."),
  ("What about history with no codes?",
   "Don't recode ten years of work orders. Go back over the last 12 months for your critical assets: that is enough to build the list and see the first recurring modes."),
  ("Should we start from ISO 14224?",
   "It is useful for its logic: asset families, then modes and causes kept apart. But it was written for petroleum, petrochemicals and natural gas. Take its structure, and draw your codes from your own failures."),
 ],
 cta_h2="See your work orders sorted by failure mode",
 cta_p="In 30 minutes, we show you work order review on a fictional fleet of 112 assets, then look at what a pilot on your data would involve.",
)
