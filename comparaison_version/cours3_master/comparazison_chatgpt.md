J'ai comparé les deux documents :

- **Ancienne version :** `Cour_3_master_old.pdf` — 15 pages.
- **Nouvelle version :** `Cour_3_master_new.pdf` — 17 pages.

La nouvelle version conserve l'essentiel du contenu pédagogique, mais comporte plusieurs évolutions intéressantes : ajout de démonstrations pratiques, actualisation de certaines illustrations, réorganisation des exercices et reformulation de l'équation radar.

Voici le détail.

# 1. Synthèse des principales différences

| Élément | Ancienne version | Nouvelle version | Évolution |
|---|---|---|---|
| Nombre de pages | 15 | 17 | +2 pages |
| Date du cours | 23 janvier 2026 | Supprimée | Modification |
| Objectifs pédagogiques | Présents en introduction | Présents en introduction et rappelés p. 5 | Ajout |
| Équation radar | Expression en fonction de la fréquence | Expression en fonction de la longueur d'onde | Reformulation |
| Démonstration RSB | Absente | TP1_RSB.py | Ajout |
| Démonstration bruit | Absente | TP2_Pbe.py | Ajout |
| Démonstration facteur de bruit | Absente | TP3_NF.py | Ajout |
| Démonstration atténuateur | Absente | TP4_att.py | Ajout |
| Exercices | Présents | Conservés et réorganisés | Modification |
| Sensibilité du récepteur | Présente | Présente | Pas de changement majeur |

# 2. Différences détaillées par partie

## A. Introduction et équation radar (pages 1 à 4)

**Ancienne version : pages 1 à 4**

**Nouvelle version : pages 1 à 4**

Modifications constatées :

- Suppression de la date du cours (23 janvier 2026).
- Suppression des indications de durée :
  - 30 minutes pour la partie équation radar ;
  - 1 h 30 pour la partie bruit et sensibilité.
- Ajout d'une diapositive présentant les objectifs pédagogiques de la partie bruit et sensibilité (nouvelle page 5).

### Modification de l'équation radar

C'est une modification intéressante sur le plan de la présentation mathématique.

Ancienne version :

\[
P_r=P_e+G_e+G_r+\sigma+16,6
-20\log(f_{MHz})-40\log(D)
\]

Nouvelle version :

\[
P_r=P_e+G_e+G_r+\sigma
+20\log(\lambda)-33-40\log(D)
\]

Les deux expressions sont mathématiquement équivalentes, avec les unités indiquées dans le cours.

La nouvelle présentation utilise directement la longueur d'onde plutôt que la fréquence. Elle est donc cohérente avec l'expression fondamentale de l'équation radar. 

Il ne s'agit pas d'une modification du modèle physique.  Cour_3_master_old.pdf

## B. Rapport signal sur bruit (RSB) (pages 5 à 8)

**Ancienne version : pages 5 à 7**

**Nouvelle version : pages 5 à 8**

C'est une partie qui a été enrichie.

Principales modifications :

1. Ajout d'une diapositive présentant les objectifs de la partie bruit et sensibilité.
2. Ajout d'une démonstration expérimentale :
   - `TP1_RSB.py`
   - Nouvelle page 6.
3. Modification de l'illustration de l'exercice d'application :
   - Ancienne version : représentation graphique du signal autour de 2,65 GHz.
   - Nouvelle version : capture d'écran d'un analyseur de spectre autour de 1 GHz.

Les quatre questions de l'exercice sont conservées.

L'expression de la puissance de bruit thermique et les exercices associés sont également conservés.

**Mon observation :** l'ajout de TP1_RSB.py est intéressant. Il permet de passer d'une présentation théorique à une démonstration expérimentale du rapport signal sur bruit. 

## C. Puissance de bruit et importance du filtrage (page 9)

**Ancienne version : page 8**

**Nouvelle version : page 9**

Ajout important :

- Introduction d'une démonstration `TP2_Pbe.py`.
- Ajout d'illustrations du montage expérimental avec générateur RF et mesureur de puissance.
- Conservation de l'illustration montrant l'effet de la RBW (100 kHz, 10 kHz et 1 kHz).

Les quatre questions de l'exercice sont identiques.

La nouvelle version apporte donc un support expérimental supplémentaire. 

## D. Dégradation du RSB par le récepteur (pages 10 et 11)

**Ancienne version : pages 8 et 9**

**Nouvelle version : pages 10 et 11**

Les notions abordées restent identiques.

Cependant, les illustrations ont été remaniées :

- Modification du schéma représentant le récepteur.
- Nouvelle représentation avec un amplificateur RF, son gain et son facteur de bruit.
- Modification des captures d'écran des spectres en entrée et en sortie.

La définition du facteur de bruit reste identique :

\[
NF(dB)=RSB_e(dB)-RSB_s(dB)
\]

### Ajout d'une démonstration

La nouvelle version introduit également :

`TP3_NF.py`

Cette démonstration n'existait pas dans l'ancienne version.

L'exercice de calcul du facteur de bruit et de détermination du niveau de signal nécessaire pour obtenir un RSB de sortie de 10 dB est conservé. 

## E. Exercices sur le facteur de bruit (pages 12 et 13)

**Ancienne version : pages 10 et 11**

**Nouvelle version : pages 12 et 13**

Les deux exercices sont conservés :

- Exercice 1 : détermination du RSB de sortie et des puissances du signal et du bruit.
- Exercice 2 : détermination du gain, du facteur de bruit et de la bande passante équivalente de bruit.

Les illustrations ont été repositionnées et les deux exercices sont maintenant présentés sur deux pages réorganisées.

Je ne relève pas de modification significative dans les questions.

## F. Facteur de bruit d'un atténuateur (page 14)

**Ancienne version : page 12**

**Nouvelle version : page 14**

Les questions sont conservées.

En revanche, la nouvelle version introduit une démonstration supplémentaire :

`TP4_att.py`

Elle est accompagnée d'un schéma de montage avec générateur RF, atténuateur et analyseur de spectre.

C'est un ajout pédagogique intéressant pour illustrer le facteur de bruit d'un atténuateur.

La partie suivante, consacrée à l'association des quadripôles, est également illustrée par un schéma représentant deux quadripôles successifs. Cour_3_master_new\.pdf

## G. Association de quadripôles et exercices (pages 15 et 16)

**Ancienne version : pages 13 et 14**

**Nouvelle version : pages 15 et 16**

Le contenu mathématique de la formule de Friis est conservé.

L'exercice portant sur l'association antenne-câble-LNA est conservé.

L'exercice d'examen UPMC M2 CIRF (2008) est également conservé, avec son schéma de récepteur RF.

La numérotation a cependant changé :
- Ancienne version : exercices d'application n° 1 et n° 2.
- Nouvelle version : premier exercice sans numéro, puis exercice d'application n° 3.

À noter : la nouvelle version reprend la sensibilité du récepteur à la page 16, avec la même définition et le même exemple numérique que l'ancienne version (page 14).

## H. Complément : bande passante équivalente de bruit (page 17)

**Ancienne version : page 15**

**Nouvelle version : page 17**

Aucun changement de fond constaté.

Les deux questions sur la bande passante équivalente de bruit et la puissance du bruit sont conservées.

---

# 3. Les ajouts les plus importants de la nouvelle version

Voici les quatre ajouts que je retiendrais :

| Page nouvelle | Ajout | Fichier associé |
|---|---|---|
| 6 | Démonstration du RSB | TP1_RSB.py |
| 9 | Démonstration du bruit et filtrage | TP2_Pbe.py |
| 11 | Démonstration du facteur de bruit | TP3_NF.py |
| 14 | Démonstration du facteur de bruit d'un atténuateur | TP4_att.py |

Ces ajouts constituent la principale évolution pédagogique du document.

# 4. Mon bilan

Globalement, la nouvelle version est une évolution positive de l'ancienne.

**Les améliorations :**
- Introduction de quatre démonstrations pratiques.
- Meilleure articulation entre théorie et expérimentation.
- Actualisation de certaines illustrations.
- Reformulation de l'équation radar.
- Présentation plus explicite des objectifs de la partie bruit.

**Quelques points à vérifier avant diffusion :**

1. **Numérotation des exercices :** vérifier la cohérence entre les exercices 1, 2 et 3.
2. **Équation radar :** vérifier que les unités associées à la longueur d'onde et à la distance sont suffisamment explicites pour les étudiants.
3. **Démonstrations Python :** vérifier que les quatre fichiers TP1_RSB.py, TP2_Pbe.py, TP3_NF.py et TP4_att.py sont bien accessibles aux étudiants.
4. **Répartition temporelle :** les indications de durée des deux grandes parties ont disparu. Si elles étaient utiles pour organiser les séances, il serait intéressant de les réintroduire.

### Conclusion

Je ne relève pas de suppression majeure de contenu pédagogique dans la nouvelle version.

La nouvelle version conserve le programme de l'ancienne tout en ajoutant une dimension expérimentale intéressante.

**Mon avis : la nouvelle version peut servir de base à la diffusion, après vérification des quatre démonstrations Python et de la numérotation des exercices.**
