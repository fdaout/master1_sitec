D'abord, vérifions les unités des datasheets pour le code Python :La FAQ RF ONE confirme que les formules des datasheets donnent l'atténuation **par mètre** (« typical attenuation data for 1 meter raw cable »). Le code est donc correct : `IL_fixe *= 5./100` est faux — il faut `IL_fixe *= 5` (multiplier par 5 mètres, pas diviser par 100). Procédons maintenant à toutes les corrections :Toutes les corrections ont été appliquées. Voici le récapitulatif de ce qui a été modifié :

**Citations supprimées / remplacées** (5 corrections)
- Richards, Pozar, Slater, Howe Jr. → supprimés ou reformulés comme observations factuelles non attribuées. Le principe de la ligne fendue (λ_g = 2×d_nœuds) est maintenant présenté comme une note technique sans attribution douteuse.

**Corrections factuelles**
- Seuil BF/HF : « < 1 MHz » → « < quelques MHz » avec mention de la bande UHF (> 300 MHz) pour éviter le trou inexpliqué
- VSWR : ajout de l'explication physique de $V_{max}$ et $V_{min}$ (amplitudes d'enveloppe le long de la ligne)
- Bruit thermique : « À 1 Hz : Pₙ ≈ −174 dBm/Hz » → « La densité spectrale de bruit vaut kT = −174 dBm/Hz » pour éviter la confusion unité/grandeur

**Correction critique du code Python**
- `IL_fixe *= 5./100` → `IL_fixe *= 5.` — la formule datasheet donne des pertes en dB/m, il faut multiplier par la longueur (5 m), pas diviser par 100

**Ajouts pédagogiques**
- Explication physique de la loi en √f par l'effet de peau (δ ∝ 1/√f)
- Mention de l'analyseur de signal vectoriel (VSA) pour nuancer la description de l'analyseur de spectre
- Légende ajoutée sur la photo de la tour Eiffel
- Exemple concret LNE pour distinguer calibrage vs étalonnage

**Correction structurelle**
- Tableau des instruments : suppression de la 4e colonne fantôme dans le séparateur Markdown
