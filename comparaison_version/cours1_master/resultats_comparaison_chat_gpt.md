# Comparaison des deux versions du cours – Leçon 1

J'ai comparé les deux PDF :

- **Ancienne version :** `Cours_1_master_old.pdf` — 40 pages (15 janvier 2026).
- **Nouvelle version :** `Cours1_master_new.pdf` — 38 pages (sans date sur la page de garde).

La nouvelle version n'est pas simplement une correction de mise en page. Elle apporte plusieurs évolutions pédagogiques et scientifiques, notamment dans la première partie sur les mesures hyperfréquences et dans la partie consacrée à l'analyseur de spectre.

**Mon constat général : la nouvelle version est plus explicative, plus progressive et comporte davantage d'éléments techniques.** Elle améliore notamment les explications sur les pertes, le calibrage et la sensibilité de l'analyseur de spectre.

Voici le détail.

## 1. Première partie : spécificités des mesures hyperfréquences

| Sujet | Ancienne version | Nouvelle version |
|---|---|---|
| Basse fréquence | Seuil indiqué à 1 MHz | Seuil indiqué à quelques MHz |
| Régime HF | Présentation générale | Explication plus détaillée du régime UHF (> 300 MHz) |
| Ondes stationnaires | Définition du ROS | Ajout des amplitudes maximales et minimales de tension |
| Ligne fendue | Deux citations historiques | Présentation pédagogique conservée, citations supprimées |
| Pertes dans les câbles | Présentation des pertes | Ajout de leur origine physique |
| Effet de peau | Absent | Ajout d'une explication et de la profondeur de peau |

### Modifications particulièrement intéressantes

**A. Ajout sur l'effet de peau**

La nouvelle version explique l'origine physique de l'augmentation des pertes conductrices :

\[
\delta=\sqrt{\frac{\rho}{\pi f\mu}}
\]

Elle précise que la profondeur de peau diminue en \(1/\sqrt f\).

C'est un ajout intéressant pour les étudiants : on passe d'un simple constat expérimental à une explication physique.

**B. Définition des ondes stationnaires**

La nouvelle version ajoute explicitement :

- \(V_{\max}\) : amplitude maximale ;
- \(V_{\min}\) : amplitude minimale ;
- leur correspondance avec les nœuds et ventres de l'onde stationnaire.

C'est une amélioration pédagogique pertinente.

**C. Suppression de citations historiques**

Deux citations ont disparu :
- Paul I. Richards ;
- J. C. Slater.

La phrase sur l'importance historique de la mesure des ondes stationnaires est conservée, mais sans attribution.

## 2. Modification importante : l'exemple de mesure de S11

C'est l'une des modifications les plus importantes de la première partie.

### Ancienne version

Page 7 : présentation d'une mesure de \(S_{11}\) d'une charge réactive avec une calibration « response seule ».

### Nouvelle version

Pages 6 et 7 : remplacement par un exemple numérique plus développé.

Le système étudié est constitué de :

- Générateur : 50 Ω ;
- Ligne : 45 Ω, longueur 20 cm ;
- Charge : 75 Ω.

La nouvelle version présente :
- le schéma du montage ;
- la définition du plan de mesure ;
- l'évolution de \(S_{11}\) entre 1 et 8 GHz ;
- les valeurs minimale et maximale de \(S_{11}\).

Résultats indiqués :

| Paramètre | Valeur |
|---|---:|
| S11 minimal | -13,98 dB |
| Fréquence correspondante | 2,120 GHz |
| S11 maximal | -10,50 dB |
| Fréquence correspondante | 3,975 GHz |

C'est une évolution intéressante : l'étudiant comprend mieux que la mesure dépend du plan de référence et des caractéristiques de la ligne.

**Mon avis :** cet exemple est plus pertinent pédagogiquement que la simple présentation d'une mesure sur diagramme de Smith. Il permet de montrer concrètement l'influence d'une ligne de transmission sur une mesure de réflexion.

## 3. Calibrage et traçabilité

La nouvelle version développe sensiblement cette partie.

L'ancienne version présentait :
- la distinction entre calibrage et étalonnage ;
- les méthodes SOLT et TRL ;
- une illustration de mesure de charge réactive.

La nouvelle version ajoute une explication concrète :

- connecter des charges OPEN/SHORT/LOAD sur un VNA pour corriger ses erreurs internes ;
- envoyer ces charges au laboratoire national (LNE) pour vérifier leurs valeurs.

La distinction entre calibrage et étalonnage devient ainsi beaucoup plus compréhensible.

La nouvelle version conserve également l'illustration montrant l'importance du calibrage sur la mesure d'un filtre.

C'est une amélioration que je trouve particulièrement intéressante pour un cours de Master.

## 4. Panorama des instruments

Le contenu reste globalement identique.

Les instruments présentés sont toujours :
- Analyseur de spectre ;
- VNA ;
- Générateur RF ;
- Powermeter ;
- Oscilloscope haute fréquence ;
- Sonde de champ proche.

Les illustrations des instruments sont également conservées.

Les principales modifications concernent la présentation :
- reformulation de certains paragraphes ;
- harmonisation des listes ;
- réorganisation de quelques tableaux ;
- suppression de pages de synthèse intermédiaires.

La nouvelle version conserve le tableau comparatif permettant de choisir un instrument en fonction de la mesure recherchée.

## 5. Analyseur de spectre : principe et architecture

C'est probablement la partie qui a le plus évolué sur le plan technique.

### A. Principe de fonctionnement

La nouvelle version ajoute une explication du principe du balayage :

- accord continu de l'oscillateur local ;
- conversion vers une fréquence intermédiaire fixe ;
- filtrage et détection ;
- conservation d'une résolution RBW constante.

Elle développe également le rôle du mélangeur en ajoutant :
- les produits d'intermodulation ;
- les produits parasites ;
- la fréquence image ;
- le rôle du filtre de présélection.

Ces ajouts sont intéressants pour expliquer les limites d'un analyseur de spectre réel.

### B. Temps de balayage et RBW

L'ancienne version présentait une relation simplifiée faisant intervenir le SPAN, le RBW et le VBW.

La nouvelle version introduit une relation faisant intervenir le carré du RBW :

\[
T_{\mathrm{sweep}}\geq k\frac{\mathrm{SPAN}}{\mathrm{RBW}^2}
\]

Elle précise ensuite l'influence du VBW sur le temps de balayage.

C'est une évolution technique importante, même si la présentation de la formule mérite une vérification typographique dans le PDF.

### C. Choix du VBW

L'ancienne version proposait une règle générale :

\[
VBW=RBW/10
\]

La nouvelle version distingue trois situations :

| Situation | Recommandation |
|---|---|
| Mesure de bruit | VBW = RBW/10 |
| Signal CW propre | VBW = RBW |
| Signal modulé | VBW adapté à la largeur du signal |

C'est une très bonne amélioration pédagogique : l'étudiant comprend que le choix dépend du signal étudié.

### D. Plancher de bruit et facteur de bruit

La nouvelle version apporte une précision importante.

Ancienne version :
- RBW = 1 kHz ;
- plancher théorique de -144 dBm ;
- hypothèse NF = 0 dB.

Nouvelle version :
- même résultat théorique ;
- ajout du facteur de bruit réel de l'instrument ;
- exemple avec NF compris entre 15 et 25 dB ;
- plancher de bruit estimé entre -129 et -119 dBm.

Elle précise également que NF = 0 dB est une limite théorique inaccessible.

C'est un ajout scientifique pertinent.

## 6. Étude de cas : analyse d'un spectrogramme à 800 MHz

Cette partie a également été améliorée.

### A. Correction de la notion de sensibilité

C'est une modification particulièrement importante.

**Ancienne version (page 27)**

La conclusion indiquait :

> La sensibilité de l'analyseur de spectre est de -55 dBm avec un RSB = 0 dB.

**Nouvelle version (page 25)**

La conclusion distingue désormais :
- le DANL affiché : -55 dBm ;
- la sensibilité effective pour un RSB de 10 dB : environ -45 dBm.

Elle précise que le DANL n'est pas la sensibilité.

C'est une correction pédagogique essentielle. Elle évite de confondre plancher de bruit et niveau minimal détectable.

### B. Analyse du signal à 800 MHz

Les observations sont globalement identiques :
- porteuse à 800 MHz ;
- puissance de 0 dBm ;
- harmonique 2 à 1,6 GHz ;
- différence de 35 dBc ;
- plancher de bruit autour de -55 dBm.

La présentation est légèrement reformulée.

### C. Questions proposées aux étudiants

Une modification intéressante apparaît dans l'exercice « Analyse d'un spectre ».

Ancienne version :
- Déterminer la sensibilité de l'analyseur.

Nouvelle version :
- Déterminer la sensibilité avec un RSB de 10 dB.

La nouvelle formulation est plus rigoureuse et cohérente avec les explications précédentes.

### D. Influence du RBW

La nouvelle version ajoute une explication physique :

\[
P_{\mathrm{bruit}}\propto RBW
\]

Elle explique que la diminution du RBW réduit la puissance de bruit intégrée dans le filtre IF et abaisse ainsi le plancher de bruit.

C'est un ajout utile pour donner du sens aux manipulations expérimentales.

---

## 7. Modifications secondaires

J'ai également relevé plusieurs changements moins importants.

| Élément | Modification |
|---|---|
| Date du cours | Suppression du 15 janvier 2026 |
| Durées des parties | Suppression de plusieurs indications de durée (30 min, 20 min, 40 min...) |
| Citations | Certaines attributions historiques sont supprimées ou corrigées |
| Figure de mesure S11 | Remplacement de l'exemple de charge réactive |
| Numérotation des figures | Décalage lié aux modifications |
| Listes | Harmonisation des puces et de la présentation |
| Pagination | Passage de 40 à 38 pages |
| Synthèses intermédiaires | Certaines pages de synthèse ont été supprimées ou regroupées |

À noter : la citation initialement attribuée à Heinrich Hertz est désormais présentée comme un proverbe RF, avec la mention que son attribution à Hertz n'est pas vérifiée. C'est une bonne précaution.

---

# 8. Bilan général et points à vérifier

Voici mon appréciation des modifications.

| Partie | Évolution | Appréciation |
|---|---|---|
| Introduction aux hyperfréquences | Quelques compléments | Bonne |
| Ondes stationnaires | Explications enrichies | Très bonne |
| Pertes et effet de peau | Ajout physique | Très bonne |
| Mesure de S11 | Nouvel exemple numérique | Très bonne |
| Calibrage / étalonnage | Explication concrète | Très bonne |
| Panorama des instruments | Peu de changements | Correcte |
| Architecture de l'analyseur | Explications enrichies | Très bonne |
| RBW / VBW | Recommandations contextualisées | Très bonne |
| DANL / sensibilité | Correction importante | Excellente |
| Étude de cas à 800 MHz | Quelques précisions | Bonne |

## 9. Quelques points techniques que je vérifierais avant de diffuser le nouveau PDF

J'ai identifié quatre points qui méritent une attention particulière.

**1. Formule du temps de balayage**

La nouvelle version donne :

\[
T_{\mathrm{sweep}}\geq k\frac{SPAN}{RBW^2}
\]

Cette relation est cohérente avec le comportement classique d'un analyseur à balayage. En revanche, la formule complémentaire faisant intervenir le VBW mérite une vérification de sa notation et de sa présentation.

**2. Exemple de mesure de S11**

La ligne de 45 Ω et la charge de 75 Ω constituent un bon exemple.

Il faudrait toutefois bien distinguer :
- la réflexion à l'interface ligne-charge ;
- la réflexion ramenée au plan de mesure du générateur ;
- l'influence de la longueur électrique de la ligne.

C'est justement ce qui rend cet exemple intéressant pour les étudiants.

**3. Sensibilité de l'analyseur de spectre**

La nouvelle version donne un plancher de bruit de -55 dBm avec une RBW de 10 MHz, puis une sensibilité de -45 dBm pour un RSB de 10 dB.

Il faudrait vérifier que cette valeur est bien cohérente avec les captures d'écran et les réglages réellement utilisés sur le FSP3.

**4. Notation de la fréquence image**

La nouvelle version donne :

\[
f_{\mathrm{image}}=f_{LO}+f_{IF}
\]

Il serait utile de préciser qu'il s'agit du cas de la conversion haute, pour éviter de généraliser cette expression à toutes les architectures superhétérodynes.

---

# 10. Ma conclusion

Je trouve que la nouvelle version constitue une réelle amélioration du support de cours.

Trois évolutions me semblent particulièrement réussies :

1. **L'exemple de mesure de S11** : il permet de mieux comprendre l'influence de la ligne et du plan de mesure.
2. **La distinction DANL / sensibilité** : elle corrige une confusion importante pour les étudiants.
3. **Les explications sur l'analyseur de spectre** : elles donnent davantage de sens aux paramètres RBW, VBW et au temps de balayage.

La nouvelle version est donc globalement plus adaptée à un enseignement de Master 1 en électronique et hyperfréquences.

**Mon conseil :** je conserverais cette nouvelle version comme base de travail et je ferais une dernière relecture ciblée des quatre points techniques précédents avant de la diffuser.

Les deux documents ont bien été comparés sur l'ensemble de leurs 38 et 40 pages, et pas uniquement sur les premières pages.
