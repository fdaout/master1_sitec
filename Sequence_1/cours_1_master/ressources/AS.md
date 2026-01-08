# Slides – **Analyseur de spectre : Principe et architecture**  
*(40 minutes – Leçon 1, Partie 3 du plan de cours)*

---

## Slide 1 : Objectifs de la section

> *« L’analyseur de spectre est l’instrument le plus utilisé en hyperfréquence — mais aussi le plus mal compris. »*  
> — **Keysight Technologies**, *Spectrum Analysis Basics*

À l’issue de cette section, vous serez capable de :
- Expliquer le **principe fondamental** d’un analyseur de spectre (SA),
- Identifier les **architectures principales** (superhétérodyne vs FFT),
- Interpréter les **paramètres clés** : RBW, VBW, DANL, P1dB,
- Choisir les **modes de détection** adaptés à votre signal.

---

## Slide 2 : Qu’est-ce qu’un analyseur de spectre ?

Un **analyseur de spectre** est un instrument qui **mesure la puissance d’un signal en fonction de la fréquence**.

Contrairement à un oscilloscope (domaine temporel), il opère dans le **domaine fréquentiel** :

$$
P(f) = \left| \mathcal{F}\{v(t)\} \right|^2
$$

Il ne fournit **pas la phase** → c’est un instrument **scalaire**.

> *« Le spectre est la signature d’un signal RF. L’analyseur de spectre en est le lecteur. »*

---

## Slide 3 : Deux grandes architectures

### 1. **Superhétérodyne** (la plus répandue)
- Utilise un **mélangeur** + **oscillateur local (LO)** pour transposer le signal à une **fréquence intermédiaire (IF)**.
- Filtre IF étroit → **haute sélectivité**.
- Idéal pour signaux **CW**, **modulés**, ou **faibles**.

### 2. **FFT (Fast Fourier Transform)**
- Échantillonne le signal temporel → transformée de Fourier numérique.
- Très rapide, mais **bande passante limitée** par la fréquence d’échantillonnage.
- Utilisé dans les **analyseurs modernes hybrides** (ex : Real-Time Spectrum Analyzers).

![Comparaison architecture SA](https://www.keysight.com/us/en/assets/7018-06864/images/spectrum-analyzer-architectures.png)  
*Source : [Keysight – Spectrum Analysis Basics, Fig. 2-1](https://www.keysight.com/us/en/assets/7018-06864/application-notes/5952-0292.pdf)*

---

## Slide 4 : Architecture superhétérodyne – Blocs clés

```
Signal RF → Atténuateur → Mélangeur → Filtre IF → Détecteur → Filtre vidéo → Affichage
                     ↑
                 Oscillateur Local (LO)
```

- **Atténuateur d’entrée** : protège le mélangeur, ajuste le niveau.
- **Mélangeur** : non-linéaire → crée $f_{IF} = |f_{RF} - f_{LO}|$.
- **Filtre IF** : définit la **bande passante de résolution (RBW)**.
- **Détecteur** : convertit le signal IF en tension DC proportionnelle à la puissance.
- **Filtre vidéo (VBW)** : lisse l’affichage (pas de résolution fréquentielle !).

> *« Le mélangeur est le cœur — et la faiblesse — de l’analyseur de spectre. »*

---

## Slide 5 : Paramètres essentiels – RBW & VBW

### Bande passante de résolution (**RBW**)
- Largeur du filtre IF.
- Plus RBW est **petit**, plus la **résolution fréquentielle** est fine… mais le **temps de balayage augmente** :
  $$
  T_{\text{scan}} \propto \frac{\text{Span}}{\text{RBW}^2}
  $$

### Bande passante vidéo (**VBW**)
- Filtre **après détection** → réduit le **bruit aléatoire**.
- Ne change **pas la résolution**, seulement l’**apparence** du trace.

> ✅ **Règle pratique** :  
> - RBW ≤ 1/10 de l’espacement spectral à résoudre.  
> - VBW ≤ RBW pour lisser sans masquer les crêtes.

---

## Slide 6 : Sensibilité et dynamique

### Plancher de bruit (**DANL** – Displayed Average Noise Level)
- Niveau minimal détectable.
- À température ambiante (290 K) :
  $$
  P_n = -174\ \text{dBm/Hz} + 10\log_{10}(\text{RBW}) + \text{Facteur de bruit}
  $$
  Exemple : RBW = 1 kHz → $P_n \approx -144$ dBm (si NF = 0 dB).

### Compression et intermodulation
- **P1dB** : puissance d’entrée où le gain chute de 1 dB → limite supérieure.
- **TOI (Third-Order Intercept)** : prédit les produits d’intermodulation.
- Zone utile = entre **DANL** et **P1dB** → **plage dynamique**.

![DANL, P1dB, TOI](https://www.keysight.com/us/en/assets/7018-06864/images/dynamic-range-sa.png)  
*Source : Keysight – Spectrum Analysis Basics, Fig. 3-5*

---

## Slide 7 : Modes de détection

Le détecteur choisit **quelle valeur** afficher pour chaque point de fréquence :

| Mode | Utilisation typique |
|------|---------------------|
| **Peak** | Signaux transitoires, pics d’intermodulation |
| **Sample** | Signaux aléatoires (bruit), rapide |
| **Average** | Mesure de puissance moyenne (bruit, signaux modulés) |
| **RMS** | Puissance vraie (signaux complexes, OFDM) |
| **Min/Max Hold** | Surveillance d’événements rares |

> *« Choisir le mauvais mode de détection, c’est comme mesurer la température avec un thermomètre à mercure… en le lisant une fois par heure. »*

---

## Slide 8 : Limites et artefacts courants

- **Signaux hors bande** : peuvent se replier (images) si le filtre d’entrée est insuffisant.
- **Harmoniques du LO** : créent des faux signaux.
- **Compression** : si atténuation d’entrée trop faible → distorsion.
- **RBW trop large** : masque des signaux proches → **fausse interprétation**.

✅ **Bonnes pratiques** :
- Toujours commencer avec **atténuation automatique** ou ≥ 10 dB.
- Réduire RBW progressivement.
- Vérifier la stabilité du trace avec VBW.

---

## Slide 9 : Résumé visuel – Ce qu’il faut retenir

| Concept | Symbole / Formule | Importance |
|--------|-------------------|-----------|
| Architecture | Superhétérodyne | Standard industriel |
| RBW | $\downarrow$ → meilleure résolution | Contrôle finesse spectrale |
| DANL | $-174 + 10\log_{10}(\text{RBW}) + \text{NF}$ | Limite inférieure |
| P1dB / TOI | — | Limite supérieure |
| Mode de détection | Peak, RMS, Avg… | Adaptation au signal |

> 🔧 **Métaphore pédagogique** :  
> *Un analyseur de spectre, c’est comme un microscope fréquentiel : le RBW est la puissance de grossissement, le DANL est la clarté de l’objectif.*

---

## Slide 10 : Ressources & lectures

- 📘 **Document incontournable** :  
  [Keysight – *Spectrum Analysis Basics* (PDF gratuit)](https://www.keysight.com/us/en/assets/7018-06864/application-notes/5952-0292.pdf)
- 📺 **Vidéos** :
  - [w2aew – How a Spectrum Analyzer Works](https://www.youtube.com/watch?v=QjPZjF4jJ8w)
  - [The Signal Path – SA Deep Dive](https://www.youtube.com/watch?v=K7K8VxXxJdE)
- 🛠️ **Outils** :
  - Simulateur en ligne : [RF Calculator – Qorvo](https://www.qorvo.com/design-hub/rf-calculators)
  - Logiciel libre : *GNU Radio* + *RTL-SDR* pour expérimentation basse fréquence

---

> ✅ **Prochaine étape** : Démonstration pratique – lecture de spectrogrammes, identification de bruit de phase, harmoniques et produits d’intermodulation.

*Fin de la section – Préparez vos questions sur le RBW !*
