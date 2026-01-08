# Slides – **Démonstration / Étude de cas : lecture d’un spectrogramme**  
*(30 minutes – Leçon 1, Partie 4 du plan de cours)*

---

## Slide 1 : Objectifs de la démonstration

> *« Voir, c’est comprendre. Mesurer, c’est confirmer. »*  
> — **Heinrich Hertz**, pionnier des ondes électromagnétiques

À l’issue de cette étude de cas, vous saurez :
- **Interpréter un spectrogramme** d’un signal réel ou simulé,
- **Identifier** les composantes clés : porteuse, harmoniques, bruit de phase, produits d’intermodulation,
- Appliquer les **bonnes pratiques** (RBW, atténuation, mode de détection),
- **Diagnostiquer** une mesure suspecte.

---

## Slide 2 : Contexte de la démonstration

**Scénario pédagogique** :  
Vous recevez un signal RF à 2.4 GHz (ex : émetteur WiFi ou oscillateur local).  
Votre mission : **valider sa pureté spectrale** à l’aide d’un analyseur de spectre.

**Équipement simulé** :
- Analyseur de spectre (Keysight N9000B ou équivalent logiciel),
- Générateur de signaux (source du DUT),
- Câble SMA de 30 cm,
- Atténuateur 10 dB (pour protection).

> *« Un bon ingénieur ne se contente pas du trace — il se demande ce qu’il ne voit pas. »*

---

## Slide 3 : Capture 1 – Vue générale (Span = 100 MHz)

![Spectrogramme large bande](https://www.keysight.com/us/en/assets/7018-06864/images/spectrum-analyzer-example-wide.png)  
*Source : Keysight – Spectrum Analysis Basics, Fig. 4-1*

**Observations** :
- Pic principal à **2.400 GHz** → porteuse,
- Harmoniques visibles à **4.8 GHz** (2e) et **7.2 GHz** (3e),
- Fond de bruit à ≈ **–120 dBm** (RBW = 100 kHz),
- Aucun autre émetteur visible dans la bande ISM.

✅ **Première conclusion** : le signal est **dominant**, mais les harmoniques doivent être quantifiées.

---

## Slide 4 : Zoom sur la porteuse – Bruit de phase

![Bruit de phase autour de la porteuse](https://www.keysight.com/us/en/assets/7018-06864/images/phase-noise-measurement.png)  
*Source : Keysight – Phase Noise Measurement Techniques*

**Paramètres** :
- Span = **1 MHz**,
- RBW = **1 kHz**,
- Mode de détection : **RMS**.

**Analyse** :
- Le bruit de phase apparaît comme un « halo » autour de la porteuse,
- À **10 kHz d’écart**, niveau ≈ **–80 dBc/Hz**,
- Cela impacte la **qualité de modulation** (EVM) dans les systèmes numériques.

> *« Le bruit de phase est la signature de la stabilité d’un oscillateur. »*

---

## Slide 5 : Mesure des harmoniques

**Réglages** :
- Centre = **4.8 GHz**, Span = **100 MHz**,
- RBW = **10 kHz**, Atténuation = **20 dB**.

**Résultat** :
- Harmonique 2e à **–30 dBc** (30 dB en dessous de la porteuse),
- Spécification typique : < **–40 dBc** → **non conforme**.

🔍 **Diagnostic possible** :
- Ampli de puissance en **compression**,
- Mauvaise **linéarité** du mélangeur ou de l’oscillateur.

✅ **Action corrective** : réduire la puissance d’entrée ou ajouter un filtre passe-bas.

---

## Slide 6 : Détection de produits d’intermodulation (IMD)

**Expérience simulée** :  
Deux tonalités à **2.400 GHz** et **2.405 GHz** injectées dans un ampli non linéaire.

**Résultat attendu** :
- Produits d’intermodulation d’ordre 3 à :
  $$
  f_{\text{IM3}} = 2f_1 - f_2 = 2.395\ \text{GHz}, \quad 2f_2 - f_1 = 2.410\ \text{GHz}
  $$

![Produits d'intermodulation](https://www.rohde-schwarz.com/us/assets/7018-06864/images/im3-measurement.png)  
*Source : Rohde & Schwarz – Intermodulation Measurements*

**Interprétation** :
- Si les pics IM3 sont à **–60 dBc**, alors **IP3 ≈ +30 dBm** (calculable),
- Cela détermine la **robustesse** du système face aux interférences.

---

## Slide 7 : Pièges courants – Ce qu’il ne faut pas faire

| Erreur | Conséquence | Bonne pratique |
|--------|-------------|----------------|
| RBW trop large (ex : 1 MHz) | Masque les harmoniques proches | Réduire RBW jusqu’à stabilité |
| Atténuation d’entrée = 0 dB | Compression du mélangeur → faux IMD | Commencer à 10–20 dB |
| Mode « Sample » sur signal modulé | Sous-estime la puissance crête | Utiliser **RMS** ou **Peak** |
| Câble endommagé | Réflexions → ondulations spectrales | Inspecter visuellement les connecteurs |

> *« Une mauvaise mesure est pire qu’aucune mesure. »*  
> — Proverbe RF

---

## Slide 8 : Exercice rapide (5 min en classe)

**Données fournies** (simulées ou capture réelle) :
- Spectre d’un oscillateur à 5.8 GHz,
- RBW = 100 kHz, VBW = 10 kHz,
- Pics observés à 5.8 GHz, 11.6 GHz, et un petit pic à 5.795 GHz.

**Questions** :
1. Que représente le pic à 11.6 GHz ?
2. Le pic à 5.795 GHz est-il un bruit, une interférence, ou un produit d’intermodulation ?
3. Proposez un réglage pour confirmer votre hypothèse.

✅ **Réponses attendues** :
1. Harmonique d’ordre 2.
2. Probablement un **bruit de phase** ou une **interférence locale**.
3. Réduire RBW à 1 kHz + zoom sur ±1 MHz.

---

## Slide 9 : Synthèse visuelle – Lecture d’un spectrogramme en 4 étapes

1. **Contexte** : fréquence centrale, span, RBW, atténuation.
2. **Porteuse** : niveau, stabilité, bruit de phase.
3. **Parasites** : harmoniques, IMD, spurs.
4. **Validation** : cohérence avec spécifications, répétabilité.

> 🧭 **Méthode RF** :  
> *« Observe → Interroge → Affine → Conclus. »*

---

## Slide 10 : Ressources pour aller plus loin

- 📊 **Données réelles** :
  - [Keysight Signal Database – Real SA Traces](https://www.keysight.com/us/en/products/software/signal-analysis/signal-database.html)
- 🛠️ **Simulateurs gratuits** :
  - *GNU Radio* + *HackRF* ou *RTL-SDR* (jusqu’à 1.7 GHz),
  - *SpectrumAnalyzerSim* (Python, sur GitHub).
- 📺 **Vidéos cas réels** :
  - [w2aew – Harmonics and IMD on a Spectrum Analyzer](https://www.youtube.com/watch?v=QjPZjF4jJ8w)
  - [The Signal Path – Phase Noise Measurement](https://www.youtube.com/watch?v=K7K8VxXxJdE)

---

> ✅ **Transition vers la Leçon 2** :  
> *Si l’analyseur de spectre nous dit « quoi », le VNA nous dira « pourquoi » — grâce aux paramètres S et au calibrage.*

*Fin de la Leçon 1 – Vous êtes maintenant capables de « lire » le langage des ondes.*
