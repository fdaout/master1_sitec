# Plan de Cours : **Appareils de Mesures Hyperfréquence**  
**Niveau :** Master 1 – Connaissances de base en hyperfréquence acquises  
**Durée totale :** 3 leçons de 2 heures (6 heures au total)  
**Objectif global :** Comprendre les principes, les architectures et l’utilisation des principaux instruments de mesure en hyperfréquence, avec une approche théorique et pratique.

---

## **Leçon 1 : Introduction aux Mesures Hyperfréquence et Analyseurs de Spectre**

### **Durée :** 2 heures  
### **Objectifs pédagogiques :**
- Comprendre les spécificités des mesures en hyperfréquence (bande passante, impédance, pertes, etc.)
- Identifier les principaux instruments de mesure en hyperfréquence
- Maîtriser le fonctionnement, les modes d’emploi et les limitations d’un analyseur de spectre

### **Contenu détaillé :**

#### **1. Spécificités des mesures hyperfréquence (30 min)**
- Rappels rapides : propagation, impédance caractéristique (50 Ω), guides d’ondes vs lignes coaxiales
- Problématiques propres aux hautes fréquences :
  - Pertes dans les câbles et connecteurs
  - Réflexions et désadaptations
  - Bruit thermique et sensibilité
- Notions de calibrage et de traçabilité

#### **2. Panorama des instruments de mesure (20 min)**
- Analyseur de spectre (SA)
- Analyseur de réseau vectoriel (VNA)
- Générateur de signaux
- Puissance-mètre
- Oscilloscope à très haute bande passante
- Champ proche / sonde de champ

#### **3. Analyseur de spectre – Principe et architecture (40 min)**
- Architecture superhétérodyne vs FFT
- Composants clés : mélangeur, filtre IF, détecteur, LO
- Paramètres essentiels :
  - Bande passante de résolution (RBW)
  - Bande passante vidéo (VBW)
  - Niveau de bruit de fond (DANL)
  - Compression du 1er étage (TOI, P1dB)
- Modes de détection (peak, RMS, average, sample)

#### **4. Démonstration / Étude de cas (30 min)**
- Lecture d’un spectrogramme : identifier des harmoniques, bruit de phase, produits d’intermodulation
- Bonnes pratiques d’utilisation (atténuation d’entrée, choix du RBW, etc.)
- Exercice rapide : interprétation de mesures réelles (fournies ou simulées)

---

## **Leçon 2 : Analyseurs de Réseau Vectoriel (VNA) – Théorie et Calibrage**

### **Durée :** 2 heures  
### **Objectifs pédagogiques :**
- Comprendre le principe de mesure des paramètres S
- Savoir configurer un VNA pour des mesures précises
- Maîtriser les méthodes de calibrage (SOLT, TRL, etc.)

### **Contenu détaillé :**

#### **1. Rappel sur les paramètres S (20 min)**
- Définition et interprétation des S11, S21, S12, S22
- Représentation : cartes de Smith, diagrammes de Bode, phase/gain
- Applications : caractérisation d’antennes, filtres, amplificateurs

#### **2. Architecture d’un VNA (30 min)**
- Principe de mesure vectorielle (amplitude + phase)
- Architecture à 1 ou 2 ports
- Composants clés : sources, récepteurs, commutateurs, références de phase
- Comparaison avec un analyseur scalaire

#### **3. Calibrage des mesures (50 min)**
- Pourquoi calibrer ? Erreurs systématiques (directivité, réflexion de la source, transmission, etc.)
- Méthodes de calibrage :
  - SOLT (Short-Open-Load-Thru)
  - TRL (Thru-Reflect-Line)
  - Comparaison des méthodes (précision, bande passante, type de connecteur)
- Procédure pas à pas d’un calibrage SOLT
- Kits de calibrage et connectique (N, SMA, 3.5mm, etc.)

#### **4. Travaux pratiques guidés (20 min)**
- Simulation ou démo logicielle (ex : Keysight ADS, NanoVNA, ou logiciel de VNA)
- Mesure d’un filtre passe-bande : lecture de S21, retour de pertes (S11)
- Impact du calibrage sur la précision

---

## **Leçon 3 : Mesures Avancées et Bonnes Pratiques en Laboratoire**

### **Durée :** 2 heures  
### **Objectifs pédagogiques :**
- Savoir choisir le bon instrument selon l’application
- Appliquer les bonnes pratiques de mesure en hyperfréquence
- Être capable de diagnostiquer des erreurs courantes de mesure

### **Contenu détaillé :**

#### **1. Choix de l’instrument selon l’application (25 min)**
- Mesure de puissance : puissance-mètre vs analyseur de spectre
- Caractérisation d’un ampli : gain, P1dB, IP3 → combinaison VNA + générateur + SA
- Mesure de bruit : facteur de bruit, analyseur de spectre avec source Y
- Mesure temporelle vs fréquentielle : oscilloscope à très haute bande passante

#### **2. Bonnes pratiques en laboratoire (35 min)**
- Manipulation des câbles et connecteurs (usure, couple de serrage)
- Gestion des pertes et désadaptations
- Blindage, mise à la terre, et rejets de mode commun
- Utilisation des atténuateurs, isolateurs, circulateurs
- Étalonnage périodique et traçabilité

#### **3. Études de cas et erreurs fréquentes (30 min)**
- Cas 1 : mesure erronée de S11 due à un mauvais calibrage
- Cas 2 : sous-estimation de la puissance à cause d’un RBW trop large
- Cas 3 : oscillations non détectées faute de bande passante suffisante
- Discussion : comment valider la cohérence d’une mesure ?

#### **4. Synthèse et perspectives (30 min)**
- Récapitulatif des instruments et de leurs domaines d’application
- Introduction aux mesures en champ proche (pour les circuits intégrés RF)
- Outils modernes : VNAs portables (ex : NanoVNA), logiciels open-source
- QCM rapide de validation des acquis (10 questions)
- Bibliographie et ressources recommandées

---

## **Ressources pédagogiques suggérées :**
- **Livres :**
  - *Microwave Measurements* – R. Collier & D. Skinner (IET)
  - *RF and Microwave Engineering* – Frank Gustrau
- **Manuels d’utilisation :**
  - Keysight / Rohde & Schwarz – guides d’application sur les VNAs et analyseurs de spectre
- **Outils logiciels :**
  - SimSmith (gratuit, pour simulations d’adaptation)
  - NanoVNA-Saver (open-source)
  - MATLAB / Python (scikit-rf) pour traitement de données S

---

## **Évaluation (optionnelle) :**
- Mini-projet : caractériser un filtre microstrip à l’aide d’un VNA simulé ou réel
- Rapport de mesure incluant : procédure de calibrage, résultats bruts, analyse d’incertitude

> **Remarque pédagogique :** Bien que le temps soit limité, privilégier les démonstrations visuelles (captures d’écran, schémas blocs, vidéos courtes) et encourager les questions en continu pour ancrer les concepts.

-----

# Spécificités des Mesures Hyperfréquence – Slides (Leçon 1, Partie 1)

> **Durée estimée :** 30 minutes  
> **Public :** Étudiants Master 1 avec bases en hyperfréquence  
> **Objectif :** Comprendre pourquoi mesurer en hyperfréquence est différent du basse fréquence, et identifier les défis pratiques liés aux pertes, réflexions, bruit et calibrage.

---

## #1. Introduction – Pourquoi les mesures en hyperfréquence sont-elles spécifiques ?

**Contenu :**
- En basse fréquence (< 1 MHz) : tensions et courants bien définis, composants « lumped » (R, L, C).
- En hyperfréquence (> 300 MHz) :
  - Les dimensions deviennent comparables à la longueur d’onde → comportement distribué.
  - Les notions de tension/courant locales perdent leur sens absolu.
  - L’impédance, les réflexions, les pertes et le bruit dominent la qualité des mesures.

**Figure :**  
Comparaison schématique d’un circuit basse fréquence (composants discrets) vs un circuit hyperfréquence (lignes microstrip, discontinuités).  
→ *Source suggérée : [Microwaves101 – Distributed vs Lumped Elements](https://www.microwaves101.com/encyclopedia/distributedelements.cfm)*

---

## #2. Propagation et impédance caractéristique

**Contenu :**
- Toute ligne de transmission a une impédance caractéristique \( Z_0 \) (généralement 50 Ω en hyperfréquence).
- Une désadaptation d’impédance → réflexions → ondes stationnaires → erreurs de mesure.
- Coefficient de réflexion : \( \Gamma = \frac{Z_L - Z_0}{Z_L + Z_0} \)
- Taux d’onde stationnaire (TOS ou VSWR) = \( \frac{1 + |\Gamma|}{1 - |\Gamma|} \)

**Figure :**  
Diagramme montrant une ligne 50 Ω terminée par une charge mal adaptée, avec onde incidente et réfléchie.  
→ *Animation utile : [PhET Wave Interference – adapté au concept](https://phet.colorado.edu/sims/html/wave-interference/latest/wave-interference_en.html) (conceptuel)*

**Vidéo recommandée (2 min) :**  
[Impedance Matching and VSWR – YouTube (RF elements)](https://www.youtube.com/watch?v=KJ7jV8k6V6I)

---

## #3. Pertes dans les câbles, connecteurs et composants

**Contenu :**
- Les pertes augmentent avec la fréquence (∝ √f pour les conducteurs, ∝ f pour les diélectriques).
- Exemples :
  - Câble SMA 1 m à 6 GHz → perte ≈ 1 à 2 dB
  - Connecteurs usés → pertes supplémentaires + réflexions
- Impact : sous-estimation de la puissance, dégradation du SNR

**Figure :**  
Graphique de pertes (dB/m) en fonction de la fréquence pour différents types de câbles (RG-58, LMR-400, semi-rigide).  
→ *Données issues de : [Times Microwave Cable Loss Calculator](https://www.timesmicrowave.com/calculator/)*

**Conseil pratique :** Toujours utiliser des câbles courts, de bonne qualité, et inspecter les connecteurs.

---

## #4. Bruit thermique et sensibilité des instruments

**Contenu :**
- Bruit thermique (Johnson-Nyquist) : \( P_n = kTB \)  
  - \( k = 1.38 \times 10^{-23} \) J/K  
  - \( T = 290 \) K (température standard)  
  - \( B \) = bande passante (Hz)
- À 1 Hz : \( P_n \approx -174 \) dBm/Hz
- Pour un analyseur de spectre avec RBW = 1 kHz → plancher de bruit ≈ -144 dBm
- Le facteur de bruit de l’instrument dégrade encore cette limite

**Figure :**  
Schéma montrant le plancher de bruit d’un analyseur de spectre avec différentes RBW.  
→ *Exemple visuel : Keysight Application Note "Spectrum Analysis Basics" (Fig. 2-5)*

**Lien utile :**  
[Keysight – Spectrum Analysis Basics (PDF gratuit)](https://www.keysight.com/us/en/assets/7018-06864/application-notes/5952-0292.pdf)

---

## #5. Réflexions, désadaptations et erreurs systématiques

**Contenu :**
- Même un « bon » câble ou connecteur introduit des désadaptations.
- Exemple : connecteur SMA mal vissé → Γ ≈ 0.1 → VSWR ≈ 1.22 → erreur de puissance ≈ 0.1 dB… mais à 20 GHz, cela peut causer des ondulations spectrales.
- Ces erreurs sont **systématiques** → elles peuvent être corrigées par **calibrage**.

**Figure :**  
Mesure de S11 d’un câble avec et sans calibrage → ondulations dues aux réflexions multiples.  
→ *Source : [Rohde & Schwarz – VNA Basics, Fig. 12](https://www.rohde-schwarz.com/us/applications/vector-network-analyzer-basics-application-note_56280-152444.html)*

**Vidéo (3 min) :**  
[Why Calibration Matters in RF Measurements – YouTube (Rohde & Schwarz)](https://www.youtube.com/watch?v=O7cL1eJ0l6w)

---

## #6. Calibrage et traçabilité : fondements de la mesure fiable

**Contenu :**
- **Calibrage** = correction des erreurs systématiques de l’instrument et des accessoires.
- **Étalonnage** = comparaison avec des étalons traçables (ex : laboratoire national).
- En hyperfréquence, le calibrage est **obligatoire** pour des mesures quantitatives (ex : paramètres S).
- Méthodes : SOLT, TRL (abordées en leçon 2)

**Figure :**  
Chaîne de traçabilité : Étalon national → laboratoire accrédité → instrument de mesure → mesure utilisateur.

**Ressource clé :**  
[BIPM – The International System of Units (SI)](https://www.bipm.org/en/publications/si-brochure)  
[IEEE Standard 1434 – Guide for Measurement of RF Power](https://ieeexplore.ieee.org/document/95134)

---

## #7. Résumé – Les 4 piliers des mesures hyperfréquence

**Contenu (liste à puces) :**
- ✅ **Impédance contrôlée** (50 Ω partout !)
- ✅ **Pertes minimisées** (câbles courts, qualité des connecteurs)
- ✅ **Bruit compris et géré** (RBW, atténuation, facteur de bruit)
- ✅ **Calibrage systématique** (pas de mesure fiable sans !)

**Appel à l’action :**  
> « En hyperfréquence, ce que vous **ne mesurez pas** est souvent plus important que ce que vous mesurez. »

---

# 🔗 Liste de Ressources Internet Utiles

### 📘 Cours & Notes d’Application
- [Microwaves101 – The Encyclopedia of Microwave Technology](https://www.microwaves101.com)  
  → Excellent pour les bases, glossaire, et illustrations.
- [Keysight – RF & Microwave Learning Center](https://www.keysight.com/us/en/learn.html)  
  → Webinaires, notes d’application, simulateurs.
- [Rohde & Schwarz – Academy](https://www.rohde-schwarz.com/us/academy/)  
  → Cours gratuits sur les mesures RF/VNA/SA.

### 📹 Vidéos Pédagogiques
- [RF Basics – YouTube (w2aew)](https://www.youtube.com/user/w2aew)  
  → Chaîne très pratique avec démos réelles (analyseur de spectre, VNA, etc.)
- [Vector Network Analyzer Tutorial – YouTube (The Signal Path)](https://www.youtube.com/watch?v=Jk5Vw9VqNqk)  
  → Explication technique mais claire.

### 📊 Outils en Ligne
- [Pasternack – VSWR / Return Loss Calculator](https://www.pasternack.com/t-calculator/vswr-return-loss.aspx)  
- [Qorvo – RF Signal Chain Calculator](https://www.qorvo.com/design-hub/rf-calculators)  
- [NanoVNA Documentation (open-source VNA)](https://nanoradio.wordpress.com/nanovna/)

### 📚 Livres (accès académique souvent possible)
- *Microwave Engineering* – David M. Pozar (chap. 4 & 6)  
- *Handbook of Microwave Component Measurements* – Joel P. Dunsmore (Keysight Press)  
- *RF and Microwave Measurement and Modelling* – M. S. Hashmi et al.

--- 

> 💡 **Conseil pédagogique :** Projetez les figures en direct, et faites une mini-démo avec un VNA ou un analyseur de spectre (réel ou simulation) pour illustrer les pertes ou le bruit. Une image vaut mille équations !
