Franck, j’ai comparé les deux versions de ton TP3 : Caractérisation des amplificateurs du radar RaCoVa :

TP3_ampli_master_2026.pdf : 12 pages
TP3_ampli_master_2027.pdf : 11 pages

La version 2027 comporte principalement quatre modifications de contenu, dont deux importantes pour l'exploitation des mesures. Le protocole expérimental reste globalement identique.

1. Tableau récapitulatif des différences
Page	Version 2026	Version 2027	Importance
2	Compte rendu PDF par mail sous 8 jours	Compte rendu PDF sur Cours en ligne	🔴 Organisation
3	« 2450MHz »	« 2450 MHz »	🟢 Typographie
6	Notation des variables avec espacement irrégulier	Notation légèrement harmonisée	🟢 Présentation
8	Vérification du Thru : S11 et S22 < −40 dB	Seuil indiqué : < −30 dB	🔴 Technique
8	Copie d'écran du VNA uniquement	Ajout d'une analyse de la qualité de calibration	🟠 Pédagogie
10	Tableau de mesures avec fréquences f1, f2, …, 2450 MHz	Deux tableaux : extrema et valeurs à 2450 MHz	🔴 Exploitation
11	Tracé de trois ensembles de courbes	Consignes de tracé supprimées	🔴 Pédagogie
11	« Interprétation »	« Interprétation rapide des résultats »	🟠 Présentation
12 → 11	Comparaison aux spécifications du fabricant	Référence explicite aux gabarits préparés	🟠 Pédagogie
Ensemble	12 pages	11 pages	🟢 Mise en page
2. Analyse détaillée des modifications
🔴 Modification 1 : remise du compte rendu

Page 2

Version 2026 :

Compte rendu du TP à fournir au format pdf à l’adresse fdaout@parisnanterre.fr sous un délai de 8 jours (6 jours ouvrables).

Version 2027 :

Compte rendu du TP à fournir au format pdf sur cours en ligne (Nanterre).

Conséquences :

L'envoi par mail est remplacé par un dépôt sur la plateforme pédagogique.
Le délai de huit jours disparaît.
Le format PDF reste obligatoire.

Mon avis : La modification est cohérente avec une gestion centralisée des comptes rendus, mais il serait utile de préciser la date limite de dépôt.

🔴 Modification 2 : vérification de la calibration du VNA

Page 8, section 3.3

Deux changements ont été apportés.

2026 :

Les S-paramètres (S11, S22) d’un thru idéal devraient être inférieur à -40 dB, et S21/S12 proches de 0 dB.

2027 :

Les S-paramètres (S11, S22) d’un thru idéal devraient être inférieur à -30 dB, et S21/S12 proches de 0 dB.

Différence :

Le critère de réflexion passe de −40 dB à −30 dB.

Cela correspond à un assouplissement de 10 dB du seuil demandé.

En coefficient de réflexion :

−40 dB correspond à |Γ| = 0,01.
−30 dB correspond à |Γ| ≈ 0,0316.

Le seuil 2027 autorise donc un coefficient de réflexion environ 3,16 fois plus élevé.

Nouvelle consigne en 2027 :

faire une analyse rapide de la qualité de votre calibration (ex: S11 et S22 du thru, etc.)

Mon avis :

✅ L'ajout de l'analyse de calibration est pédagogiquement pertinent.

⚠️ Le seuil de −30 dB peut être acceptable comme critère pédagogique, mais il doit être adapté aux performances du VNA, du kit SOLT et aux conditions de mesure.

🔴 Modification 3 : tableaux de relevés

Page 10, section 3.4

C'est une modification importante pour le travail demandé aux étudiants.

Version 2026

Un seul tableau était proposé, avec :

La fréquence en MHz.
S21 en dB.
S11 en dB.
S12 en dB.
S22 en dB.

Les lignes prévoyaient notamment f1, f2 et 2450 MHz.

Version 2027

Le tableau est remplacé par deux tableaux distincts.

Tableau 1 : valeurs maximales et minimales sur la bande

Les étudiants doivent relever :

Le maximum et le minimum de S21.
Le maximum et le minimum de S11.
Le maximum et le minimum de S12.
Le maximum et le minimum de S22.
Les fréquences correspondantes.

Tableau 2 : valeurs à 2450 MHz

Les étudiants doivent relever les quatre paramètres S à la fréquence de 2450 MHz.

Mon analyse :

Cette modification améliore l'exploitation des mesures.

Elle distingue clairement :

Les performances de l'amplificateur sur toute la bande.
Les performances à la fréquence de fonctionnement du radar RaCoVa.

Je recommande de conserver cette modification.

🔴 Modification 4 : suppression du tracé des courbes

Section 3.5

C'est, selon moi, le changement pédagogique le plus discutable.

Version 2026

Les étudiants devaient :

Tracer S21 en fonction de la fréquence.
Tracer S11 et S22 en fonction de la fréquence.
Tracer S12 en fonction de la fréquence.
Version 2027

Ces trois consignes ont été supprimées.

La section commence directement par :

Interprétation rapide des résultats

Les étudiants doivent toujours analyser le gain, l'adaptation et l'isolation, mais sans obligation explicite de tracer les courbes.

Mon avis :

La suppression peut être justifiée si les courbes sont directement disponibles sur le VNA et enregistrées sous forme de captures d'écran.

Cependant, elle réduit le travail de représentation et d'exploitation des données.

Je recommande de conserver au minimum une comparaison graphique entre les mesures et les gabarits du fabricant.

🟠 Modification 5 : comparaison avec les spécifications

Section 3.5

2026 :

Comparer les paramètres mesurés aux fiches techniques du fabricant de l’amplificateur.

2027 :

Comparer les paramètres mesurés aux fiches techniques du fabricant de l’amplificateur (Pensez à utiliser les spécifications fournies dans le document de référence du fabricant et vos gabarits).

Mon avis :

C'est une amélioration pédagogique.

Elle établit un lien explicite entre :

La préparation théorique réalisée avant le TP.
Les mesures effectuées sur le VNA.
Les spécifications du fabricant.
3. Éléments inchangés

Les deux versions conservent :

✅ La référence de l'amplificateur ZX60-3018G-S+.

✅ Les objectifs généraux du TP.

✅ Les cinq questions de préparation.

✅ La liste du matériel nécessaire.

✅ Le calcul de l'atténuateur de protection du VNA.

✅ La marge de sécurité de 5 dB.

✅ Le calcul de la puissance d'entrée pour rester en régime linéaire.

✅ La procédure de calibration SOLT.

✅ Le montage de mesure avec atténuateur.

✅ La mesure des quatre paramètres S.

✅ Les consignes de démontage.

✅ Les critères généraux d'analyse du gain, de l'adaptation et de l'isolation.

4. Points techniques à surveiller

Au-delà des différences, j'ai identifié deux points qui méritent ton attention dans la version 2027.

⚠️ Calibration avec atténuateur

La procédure prévoit une calibration SOLT complète avec l'atténuateur sur le port 2.

Cette méthode demande de la prudence.

Un atténuateur placé entre le port de mesure du VNA et le plan de calibration réduit la sensibilité aux réflexions. Cela peut dégrader la précision de la correction des paramètres S, notamment S22 et S12.

Il serait pertinent de vérifier que la procédure est compatible avec les possibilités du VNA utilisé et avec la précision recherchée.

⚠️ Interprétation de S12

Le document indique :

Des valeurs de S12 très faibles [...] indiquent une bonne isolation, ce qui signifie que très peu de puissance est réfléchie de la sortie vers l’entrée de l’amplificateur.

Cette formulation est techniquement imprécise.

S12 caractérise la transmission inverse, et non la réflexion.

Je proposerais :

Des valeurs de S12 très faibles (par exemple inférieures à −30 dB) indiquent une bonne isolation inverse de l'amplificateur, c'est-à-dire une faible transmission du signal de la sortie vers l'entrée.

5. Bilan et recommandations
Critère	Version 2027
Organisation du TP	✅ Améliorée
Préparation des mesures	✅ Conservée
Protection du VNA	✅ Conservée
Vérification de calibration	✅ Enrichie
Relevé des paramètres S	✅ Amélioré
Analyse graphique	⚠️ Allégée
Comparaison avec les spécifications	✅ Améliorée
Clarté technique	⚠️ Quelques corrections souhaitables
Mes recommandations avant diffusion

Je conserverais la version 2027 en apportant quatre ajustements :

Page 2 : préciser le délai de dépôt du compte rendu.
Page 8 : conserver l'analyse de la qualité de calibration, en précisant les critères attendus.
Page 10 : conserver les deux nouveaux tableaux de relevés.
Section 3.5 : réintroduire une consigne demandant de comparer graphiquement les paramètres S mesurés aux gabarits préparés.

Je corrigerais également la définition de S12.

Conclusion

La version 2027 du TP3 est globalement plus efficace pour guider les étudiants dans l'exploitation des résultats.

Ses deux améliorations principales sont :

La distinction entre les extrema des paramètres S et leurs valeurs à 2450 MHz.
L'ajout d'une vérification argumentée de la qualité de calibration.

En revanche, la suppression des tracés de courbes constitue une réduction des exigences pédagogiques.

Pour ce TP d'hyperfréquences, je privilégierais donc une version 2027 légèrement enrichie, conservant les nouveaux tableaux tout en réintroduisant une comparaison graphique entre mesures et spécifications.
