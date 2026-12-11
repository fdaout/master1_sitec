# Comparaison entre la version 2026 avec la version 2027 (janvier 2027) 

---
## ChatGPT

J'ai comparé les deux PDF :
- **Nouvelle version :** `Cours2_master_news.pdf`
- **Ancienne version :** `cours2_M1_old.pdf`

Les deux documents comportent 43 pages. La nouvelle version ne se limite pas à une correction de forme : elle apporte plusieurs améliorations pédagogiques et scientifiques, notamment sur les mesures de puissance et la calibration des VNA.

Voici le bilan détaillé.

# 1. Modifications générales

| Élément | Ancienne version | Nouvelle version |
|---|---|---|
| Nombre de pages | 43 | 43 |
| Page de présentation | Date, présentation et sommaire | Page de titre simplifiée |
| Objectifs pédagogiques | Présents page 2 | Supprimés |
| Illustration du banc RF | Présente au début | Supprimée |
| Organisation | Certaines notions peu développées | Contenu davantage détaillé |
| Présentation | Puces classiques | Présentation harmonisée avec des encadrés |

**Première remarque :** la nouvelle version a supprimé la présentation initiale, le sommaire et les objectifs pédagogiques.

Je trouve dommage de supprimer les objectifs pédagogiques, qui étaient pourtant intéressants pour les étudiants.

# 2. Partie Powermeter (pages 1 à 14)

C'est une partie qui a été sensiblement enrichie.

## 2.1. Différents types de puissance mesurée (pages 2 et 3)

C'est une amélioration importante.

| Notion | Ancienne version | Nouvelle version |
|---|---|---|
| Puissance instantanée | Présente | Inchangée |
| Puissance moyenne | Présente | Inchangée |
| Puissance crête | Présente | Inchangée |
| Puissance impulsionnelle | Définition simplifiée | Définition et calcul précisés |
| PEP | Définition incomplète | Définition IEEE et distinction avec la puissance impulsionnelle |

**Amélioration importante concernant le PEP :**

Dans l'ancienne version, on trouvait :
> Pour une impulsion parfaitement rectangulaire, le PEP est égal à la puissance impulsionnelle.

La nouvelle version précise que cette égalité est un cas particulier et qu'il ne faut pas la généraliser aux signaux AM ou SSB.

Elle introduit également explicitement le rapport cyclique :

\[
P_p=\frac{P_{avg}}{\delta}
\]

avec :

\[
\delta=\frac{\tau}{T}
\]

C'est une clarification bienvenue.  

## 2.2. Différents types de sondes (pages 5 à 7)

La nouvelle version apporte plusieurs précisions.

**Sondes thermistances et bolomètres :**
- Ancienne version : description assez générale.
- Nouvelle version : distinction entre thermistance et bolomètre.
- Précision sur le comportement de leur résistance en fonction de la température.
- Introduction du pont de Wheatstone auto-équilibré.
- Mention de leur utilisation dans les powermeters de référence métrologique.

**Sondes à diodes :**
- Ancienne version : explication générale de la non-linéarité.
- Nouvelle version : distinction entre deux régimes de fonctionnement :
  - Régime loi carré (square-law).
  - Régime linéaire.

La nouvelle version explique également la nécessité d'une correction numérique.

**Sondes PPT :**

Ajout d'une précision indiquant que cette technologie est peu répandue dans l'environnement industriel courant.

**Bilan :** ces modifications rendent cette partie nettement plus complète. Cours2_master_news.pdf cours2_M1_old.pdf

## 2.3. Choix de la sonde (page 7)

C'est un ajout intéressant.

La nouvelle version introduit un tableau comparatif entre :
- Thermocouple ;
- Thermistance / bolomètre ;
- Diode.

Le tableau compare :
- Bande de fréquences ;
- Plage de puissance ;
- Sensibilité ;
- Vitesse de réponse ;
- Précision absolue ;
- Robustesse ;
- Coût relatif.

L'ancienne version ne proposait pas ce tableau.

C'est une bonne amélioration pédagogique : les étudiants disposent maintenant d'un outil synthétique pour choisir une sonde.

## 2.4. Paramètres secondaires (page 9)

La nouvelle version développe considérablement cette partie.

| Sujet | Ancienne version | Nouvelle version |
|---|---|---|
| Impédance d'entrée | Explication générale | Développement de l'incertitude de désadaptation |
| VSWR | Simple mention | Relation avec le coefficient de réflexion |
| Mise à zéro | Description sommaire | Explication des offsets et conditions de mise à zéro |
| Facteurs de calibration | Présentation générale | Explication de la correction en fréquence |
| Moyennage | Présent | Inchangé |
| Offset | Présent | Inchangé |

La nouvelle version introduit notamment :

\[
M=\pm20\log_{10}(1\pm|\Gamma_s||\Gamma_l|)
\]

C'est un complément intéressant pour des étudiants de niveau licence professionnelle.

# 3. Application : mesure des pertes d'insertion (pages 10 à 14)

C'est probablement la modification la plus importante de cette première partie.

## 3.1. Modification du protocole expérimental

L'ancienne version présentait une ambiguïté dans l'étape 1.

Elle indiquait :
1. Réaliser le montage avec le DUT.
2. Effectuer une mise à zéro.
3. Remplacer le DUT par un adaptateur « I ».
4. Mesurer la puissance de référence.

La nouvelle version clarifie la démarche :

1. Réaliser le montage sans DUT, avec l'adaptateur « I ».
2. Effectuer la mise à zéro du powermeter.
3. Régler et activer le générateur.
4. Mesurer la puissance de référence.

La démarche est maintenant plus cohérente avec le schéma expérimental.

## 3.2. Précision de la mesure

La nouvelle version introduit une notion supplémentaire :

L'incertitude de désadaptation, même lorsque tous les éléments sont nominalement adaptés à 50 Ω.

Une valeur indicative de ±0,1 à ±0,5 dB est mentionnée.

C'est un ajout intéressant pour sensibiliser les étudiants aux incertitudes de mesure.

## 3.3. Correction de la datasheet de l'isolateur

Une modification mérite d'être signalée :

| Caractéristique | Ancienne version | Nouvelle version |
|---|---:|---:|
| Fréquence | 2–8 GHz | 2–8 GHz |
| Insertion Loss max | 1,5 dB | 1,5 dB |
| Isolation | Typique 15 dB | Minimale 17 dB |
| Puissance admissible | 10 W / 2 W | 10 W / 2 W |
| VSWR | 1,6 | 1,6 |

**Attention :** le passage de 15 dB typiques à 17 dB minimum constitue une modification de fond. Il faudrait vérifier que cette nouvelle valeur correspond bien à la datasheet du composant RFLI-300-2.

# 4. Partie VNA (pages 19 à 38)

C'est la partie qui a été le plus fortement enrichie sur le plan pédagogique.

L'ancienne version comportait plusieurs diapositives relativement succinctes, parfois uniquement illustrées.

La nouvelle version développe les explications.

Voici les principales modifications.

| Sujet | Ancienne version | Nouvelle version |
|---|---|---|
| Présentation du VNA | Définition générale | Définition conservée et précisée |
| Applications | Peu développées | Antennes, filtres, câbles, composants passifs |
| Impédance de référence | Peu détaillée | Distinction 50 Ω / 75 Ω |
| Principe vectoriel | Explication générale | Introduction du récepteur cohérent |
| Paramètres S | Définitions simplifiées | Définition complète des quatre paramètres |
| Réglages | Présentation générale | Explication du nombre de points et de la résolution |
| Dynamique | Non développée | Introduction de la dynamique du VNA |
| Calibration | Diapositives succinctes | Explications détaillées |
| Erreurs de mesure | Peu développées | Tableau des erreurs systématiques |
| Plan de référence | Diapositive succincte | Explication pratique |
| SOLT/TOSM | Diapositive succincte | Description des quatre étalons |

## 4.1. Ajouts particulièrement intéressants

**Le récepteur cohérent**

La nouvelle version explique comment le VNA connaît la phase du signal émis et compare celle-ci à la phase du signal reçu.

C'est une explication importante pour comprendre le caractère vectoriel de l'appareil.

**Les paramètres S**

La nouvelle version donne les définitions de S11, S21, S12 et S22.

Elle insiste également sur une condition fondamentale : les autres ports doivent être chargés sur l'impédance de référence Z0.

C'est une précision particulièrement pertinente pour les TP.

**La dynamique du VNA**

Un nouveau paragraphe compare les performances :
- VNA de laboratoire : 100 à 120 dB.
- NanoVNA : environ 70 dB.

Un exemple est donné avec la mesure d'un filtre présentant 80 dB de réjection.

**Les erreurs de mesure**

La nouvelle version introduit un tableau distinguant :
- Erreur de directivité ;
- Erreur d'adaptation source/charge ;
- Erreur de réponse en fréquence.

Elle distingue ensuite les erreurs systématiques des erreurs aléatoires.

**La calibration SOLT**

La nouvelle version détaille les quatre étalons :

| Étalon | Coefficient de réflexion |
|---|---|
| Short | Γ = -1 |
| Open | Γ = +1 |
| Load | Γ = 0 |
| Through | S21 = 1 |

Elle introduit également les méthodes TRL et LRM.

**Mon avis :** ces ajouts améliorent nettement la compréhension du fonctionnement et de la calibration du VNA.

# 5. Bonnes pratiques en laboratoire (pages 39 à 43)

Cette partie a également été retravaillée.

### 5.1. Pertes dans les câbles

C'est une modification intéressante.

Ancienne version :
- Un câble SMA de 1 m à 2,45 GHz peut introduire 0,5 à 1 dB de perte.

Nouvelle version :
- Câble semi-rigide RG-405 : environ 0,2 dB/m.
- Câble flexible courant : 0,5 à 1 dB/m.

La nouvelle version apporte donc une distinction selon la technologie du câble.

### 5.2. Gestion des pertes et désadaptations

Les recommandations restent globalement identiques :
- Minimiser la longueur des câbles.
- Utiliser des câbles semi-rigides ou faible perte au-dessus de 2 GHz.
- Compenser les pertes avec Port Extension ou une calibration au plan de référence du DUT.

### 5.3. Utilisation des accessoires passifs

La nouvelle version conserve le tableau présentant :
- Atténuateurs ;
- Isolateurs ;
- Circulateurs.

Le titre est simplement simplifié.

### 5.4. Étalonnage périodique

Le contenu est conservé :
- Recalibrer après un changement de température supérieur à 5 °C.
- Recalibrer après changement de câble ou d'accessoire.
- Recalibrer toutes les 2 à 4 heures en environnement instable.
- Conserver un journal de calibration.

La checklist finale est également conservée.

---

# 6. Synthèse des modifications

Voici mon bilan global.

| Partie | Importance des modifications | Appréciation |
|---|---|---|
| Présentation générale | Suppression du sommaire et des objectifs | À revoir |
| Définitions des puissances | Clarification du PEP et de la puissance impulsionnelle | Très bonne |
| Types de sondes | Explications approfondies | Très bonne |
| Choix des sondes | Ajout d'un tableau comparatif | Très bonne |
| Paramètres secondaires | Développement des incertitudes | Très bonne |
| Mesure des pertes d'insertion | Correction du protocole expérimental | Très bonne |
| Application isolateur | Modification du critère d'isolation | À vérifier |
| VNA | Développement important des explications | Très bonne |
| Calibration | Développement des notions SOLT, erreurs et plan de référence | Très bonne |
| Bonnes pratiques | Quelques précisions supplémentaires | Bonne |

# 7. Mes remarques avant diffusion aux étudiants

J'ai identifié quelques points que je te conseille de vérifier dans la nouvelle version.

**1. Objectifs pédagogiques**

Je conserverais la diapositive « Objectifs ». Elle permet aux étudiants de comprendre ce qu'ils doivent savoir faire à l'issue du cours.

**2. Correction de l'isolateur**

Vérifier la valeur de 17 dB minimum dans la datasheet. C'est une modification importante par rapport aux 15 dB typiques de l'ancienne version.

**3. Pertes dans les câbles**

La nouvelle version indique que les pertes croissent approximativement en fonction de la fréquence. Je préciserais éventuellement que cette évolution dépend du mécanisme de pertes : pertes conductrices et pertes diélectriques ne suivent pas exactement la même loi.

**4. Présentation**

Quelques détails typographiques restent à corriger :
- Espacement avant certains signes de ponctuation.
- Quelques formulations à harmoniser.
- Vérification des tableaux et des symboles mathématiques après génération du PDF.

---

## Conclusion

La nouvelle version constitue une **amélioration significative du cours**.

Les modifications les plus intéressantes concernent :
1. La clarification des différentes puissances RF, notamment PEP et puissance impulsionnelle.
2. L'approfondissement des principes de fonctionnement des sondes.
3. La correction du protocole de mesure des pertes d'insertion.
4. Le développement de la partie VNA, notamment les paramètres S et la calibration SOLT.

À mon avis, la nouvelle version est meilleure pédagogiquement et techniquement que l'ancienne.

Je recommande néanmoins de conserver les objectifs pédagogiques et de vérifier les quelques points techniques signalés avant sa mise en ligne.

---
## gemini

Voici une comparaison détaillée des différences entre **`Cours2_master_news.pdf`** (version révisée/actualisée, 43 pages) et **`cours2_M1_old.pdf`** (ancienne version, 43 pages). Bien que les deux fichiers aient exactement le même nombre de pages et conservent la même structure globale (mesures de puissance, mesures vectorielles au VNA et bonnes pratiques de laboratoire), de nombreuses précisions techniques, formules, illustrations et reformulations ont été ajoutées ou modifiées.

---

## 1. Structure générale, mise en page et indications de durée

* **Page 1 :** Dans l'ancienne version (`cours2_M1_old.pdf`), la page de garde affiche la date du *20 janvier 2026* ainsi qu'un sommaire détaillé. Dans la nouvelle version (`Cours2_master_news.pdf`), cette page de garde avec sommaire a été retirée et le document démarre directement sur le titre *Spécificités des Mesures Hyperfréquence / Leçon 2 / Powermeter* avec l'image du wattmètre Rohde & Schwarz NRVS.


* **Mentions de durée et de parties :** Les indications de rythme/durée présentes dans l'ancienne version (par exemple *(5 minutes - Partie 1)* page 1, *(45 minutes Partie 2)* page 2, *(50 minutes - Partie 1)* page 19, *(Leçon 2 Partie 3 | Durée: 20 min)* page 39) ont été supprimées dans la version *news*.


* **Page 2 (Objectifs) :** L'ancienne version présente une photo d'un montage de laboratoire en haut de page et une liste d'objectifs (*Savoir faire une mesure avec : Un powermeter, Un analyseur de réseau vectoriel, Savoir réaliser une recette de composant, Intégrer un système RF simple (ex. Radar Doppler)*). La nouvelle version remplace cette page par l'infographie *Les Visages de la Puissance RF : Un Guide Essentiel*.



---

## 2. Mesures de puissance et sondes (pages 3 à 16)

* **Puissance impulsionnelle ($P_p$) et PEP (pages 3–4) :**
* Dans `Cours2_master_news.pdf`, la formule de la puissance impulsionnelle est formalisée avec le rapport cyclique : $P_p = P_{avg}/\delta$, où $\delta = \tau/T$ (contre $P_p = P_{avg}/\text{Cycl de service}$ dans l'ancienne version).


* La définition du **PEP** (définition IEEE, mesure sur un cycle RF au moment du pic d'enveloppe, distinction claire entre PEP et $P_p$ hors du cas particulier d'une impulsion rectangulaire) est davantage développée dans la nouvelle version.




* **Types de sondes et tableau comparatif (pages 6–8) :**
* Les descriptions des sondes **thermistance / bolomètre** et **diode** sont enrichies : mention explicite du pont de Wheatstone en auto-équilibrage et de la base métrologique pour les thermistances/bolomètres, et distinction précise entre **régime loi carré** (*square-law*, typiquement $< -20\text{ dBm}$) et **régime linéaire** avec correction numérique de linéarité pour les diodes.


* La nouvelle version ajoute un **tableau comparatif** structuré (*Thermocouple*, *Thermistance / Bolomètre*, *Diode*) selon 7 critères : bande de fréquences, plage de puissance, sensibilité, vitesse de réponse, précision absolue, robustesse aux surcharges et coût relatif.




* **Impédance, désadaptation et fonctionnalités (page 9) :**
* La nouvelle version ajoute la formule bornant l'incertitude de désadaptation : $M = \pm 20\log_{10}(1 \pm \vert{}\Gamma_s\vert{}\vert{}\Gamma_l\vert{})$ (en dB) ainsi que la relation entre $\vert{}\Gamma\vert{}$ et le VSWR.


* Les explications sur la **mise à zéro** (*Zeroing*) et les **facteurs de calibration** sont plus détaillées (procédure générateur éteint/déconnecté ou charge $50\,\Omega$, correction en fréquence déterminée en usine).




* **Protocole de mesure des pertes d'insertion (pages 11–12) :**
* L'ordre et le détail de l'**Étape 1** (*Mesure de la puissance de référence $P_{ref}$*) diffèrent : dans `Cours2_master_news.pdf`, on réalise d'abord le montage sans le DUT avec l'adaptateur « I » (générateur OFF), puis mise à zéro et passage en dBm, puis mise en marche du générateur (ON) et lecture de $P_{ref}$.


* Dans la section **Sources d'erreurs**, la nouvelle version précise l'ordre de grandeur typique de l'incertitude systématique liée au VSWR résiduel ($\pm 0,1$ à $\pm 0,5\text{ dB}$).




* **Application isolateur RFLI-300-2 (pages 14–15) :**
* Dans les éléments de correction (page 14), l'isolation indiquée passe de *Isolation typique : 15 dB* dans l'ancienne version à *Isolation minimale 17 dB* dans la nouvelle, tandis que le graphique de gabarit d'isolation (page 15) conserve un seuil tracé à `min 15.0 dB` dans les deux PDF.





---

## 3. Mesures vectorielles / VNA et bonnes pratiques (pages 17 à 43)

* **Analyseur scalaire (page 17) :** Le titre passe de *Scalar Vector Analyser (DIY)* dans `cours2_M1_old.pdf` à *Scalar Network Analyser SNA (DIY)* dans `Cours2_master_news.pdf`.


* **Paramètres S et conditions de mesure (pages 22–23) :** La nouvelle version explicite rigoureusement les définitions des quatre paramètres S pour un quadripôle à 2 ports ($S_{11}$, $S_{21}$, $S_{12}$, $S_{22}$) en insistant sur la condition « tous les autres ports chargés sur $Z_0$ » et sur l'erreur fréquente en TP consistant à laisser le port 2 en circuit ouvert.


* **Calibration et erreurs systématiques (pages 25–28) :**
* La nouvelle version introduit un tableau détaillant les trois familles d'erreurs systématiques corrigées par calibration (*Erreur de directivité*, *Erreur d'adaptation de la source/charge*, *Erreur de réponse en fréquence*) avec leur origine physique et leur effet sur la mesure.


* Elle ajoute la notion de **plan de référence** et la fonction **Port Extension** (page 26) ainsi qu'un tableau récapitulant le comportement et le coefficient de réflexion $\Gamma$ des étalons **SOLT / TOSM** (*Short*, *Open*, *Load*, *Through*) (page 28).




* **Perturbations et bonnes pratiques de laboratoire (pages 40–42) :**
* Page 40 : l'exemple de perte d'un câble SMA d'1 mètre à 2,45 GHz est affiné avec la distinction entre câble semi-rigide RG-405 ($\sim 0,2\text{ dB/m}$) et câble flexible courant ($0,5$ à $1\text{ dB/m}$), ainsi que la croissance approximative en $\sqrt{f}$.


* Page 42 : la nouvelle version ajoute la section **Blindage** (risques d'interférences/diaphonie à haute fréquence, table mise à la terre, boîtiers blindés, filtres de ligne/ferrites) avant la présentation des composants passifs (atténuateurs, isolateurs, circulateurs).

En bilan, **conservez `Cours2_master_news.pdf` comme version principale** : c'est la version la plus complète et la plus rigoureuse techniquement (formules et définitions affinées, tableaux récapitulatifs sur les sondes, les erreurs systématiques et les étalons SOLT, notions de plan de référence, *Port Extension* et blindage).

Gardez toutefois **`cours2_M1_old.pdf` en archive ou en complément** uniquement si vous avez besoin de repères précis qui ont été retirés ou modifiés :

* **Plan de cours et durées :** le sommaire de la page 1 et les indications de temps par partie (*5 min*, *45 min*, *50 min*, *20 min*).


* **Objectifs initiaux et photo de TP :** la liste des objectifs pédagogiques et la photo de montage présentes page 2.


* **Point d'attention sur la page 14–15 (RFLI-300-2) :** la nouvelle version indique *Isolation minimale 17 dB* dans la correction (contre *15 dB* dans l'ancienne), mais le graphique du gabarit reste tracé à `15.0 dB` dans les deux fichiers — un point à vérifier si vous utilisez cet exercice tel quel.



---

Voulez-vous que je vous aide à **fusionner les éléments utiles** de `cours2_M1_old.pdf` (comme le sommaire, les durées ou les objectifs) dans une version finale unique ?
