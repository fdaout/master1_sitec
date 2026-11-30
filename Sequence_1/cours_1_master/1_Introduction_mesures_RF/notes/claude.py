"""
Simulation d'un système hyperfréquence :
  Générateur 50 Ω → Ligne de transmission (Zc, 1 m, sans pertes) → Charge 75 Ω

Affichage du S11 (en dB) vu depuis le générateur, entre 1 GHz et 20 GHz.
"""

import numpy as np
import skrf as rf
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

# ─────────────────────────────────────────────
# Paramètres du système
# ─────────────────────────────────────────────
F_START   = 1e9      # 1 GHz
F_STOP    = 20e9     # 20 GHz
N_POINTS  = 1000     # résolution fréquentielle

Z_GEN     = 50.0     # impédance du générateur (Ω)
Z_LOAD    = 75.0     # impédance de la charge (Ω)
ZC        = 45.0     # impédance caractéristique de la ligne (Ω)  ← modifiez ici
LENGTH    = 1.0      # longueur de la ligne (m)
V_PHASE   = 3e8      # vitesse de phase (m/s) — ligne sans pertes dans le vide

# ─────────────────────────────────────────────
# Création de la fréquence de travail
# ─────────────────────────────────────────────
freq = rf.Frequency(F_START, F_STOP, N_POINTS, unit='hz')

# ─────────────────────────────────────────────
# Réseau 1 : ligne de transmission coaxiale sans pertes
#   skrf.media.DefinedAEpTandZ — milieu défini par Z0 et vitesse de phase
# ─────────────────────────────────────────────
media = rf.media.DefinedAEpTandZ0(
    frequency   = freq,
    z0          = ZC,       # impédance caractéristique de la ligne
    ep_r        = 1.0,      # permittivité relative (vide)
    tand        = 0.0,      # tangente de pertes (sans pertes)
)

line = media.line(d=LENGTH, unit='m', name='ligne_coax')

# ─────────────────────────────────────────────
# Réseau 2 : charge de 75 Ω terminant la ligne
#   → représentée comme un port terminé (one-port)
# ─────────────────────────────────────────────
load = media.load(Gamma0=rf.tlineFunctions.zl_2_Gamma0(ZC, Z_LOAD), name='charge_75ohm')

# ─────────────────────────────────────────────
# Connexion : ligne ** charge
#   port 0 (entrée) reste ouvert — port 1 (sortie) connecté à la charge
# ─────────────────────────────────────────────
system = rf.network.connect(line, 1, load, 0)

# Renormalisation au port d'entrée vers Z_GEN = 50 Ω
#   (si ZC == Z_GEN cette étape ne change rien, mais elle est correcte en général)
system.renormalize(Z_GEN)

# ─────────────────────────────────────────────
# Extraction du S11
# ─────────────────────────────────────────────
s11_db = 20 * np.log10(np.abs(system.s[:, 0, 0]))
freqs_ghz = freq.f / 1e9

# ─────────────────────────────────────────────
# Affichage
# ─────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(10, 5))

ax.plot(freqs_ghz, s11_db, color='#0A6EBD', linewidth=1.6, label=r'$S_{11}$')

# Annotations utiles
#gamma_max = (Z_LOAD - ZC) / (Z_LOAD + ZC)
gamma_max = (Z_LOAD - Z_GEN) / (Z_LOAD + Z_GEN)  # réflexion statique vue depuis le générateur
s11_max_db = 20 * np.log10(abs(gamma_max))
ax.axhline(s11_max_db, color='#E05C2A', linestyle='--', linewidth=1.0,
           label=rf'$\Gamma$ ref. = {s11_max_db:.2f} dB  '
                 rf'($Z_C$={Z_GEN:.0f} Ω, $Z_L$={Z_LOAD:.0f} Ω)')

ax.set_xlabel('Fréquence (GHz)', fontsize=12)
ax.set_ylabel(r'$S_{11}$ (dB)', fontsize=12)
ax.set_title(
    rf'Réflexion $S_{{11}}$ — Générateur {Z_GEN:.0f} Ω → Ligne $Z_C$={ZC:.0f} Ω, '
    rf'{LENGTH:.1f} m → Charge {Z_LOAD:.0f} Ω',
    fontsize=13
)
ax.set_xlim(freqs_ghz[0], freqs_ghz[-1])
ax.xaxis.set_major_locator(ticker.MultipleLocator(2))
ax.xaxis.set_minor_locator(ticker.MultipleLocator(1))
ax.grid(True, which='major', linestyle='-',  linewidth=0.5, alpha=0.6)
ax.grid(True, which='minor', linestyle=':', linewidth=0.3, alpha=0.4)
ax.legend(fontsize=11)

plt.tight_layout()
#plt.savefig('/mnt/user-data/outputs/s11_transmission_line.png', dpi=150)
plt.show()

# ─────────────────────────────────────────────
# Résumé numérique
# ─────────────────────────────────────────────
print(f"\n{'─'*55}")
print(f"  Système : {Z_GEN:.0f} Ω → ligne Zc={ZC:.0f} Ω / {LENGTH:.1f} m → {Z_LOAD:.0f} Ω")
print(f"  Fréquences : {F_START/1e9:.0f} – {F_STOP/1e9:.0f} GHz ({N_POINTS} pts)")
print(f"{'─'*55}")
print(f"  S11 min  : {s11_db.min():.2f} dB  @ {freqs_ghz[np.argmin(s11_db)]:.3f} GHz")
print(f"  S11 max  : {s11_db.max():.2f} dB  @ {freqs_ghz[np.argmax(s11_db)]:.3f} GHz")
print(f"  S11 DC   : {s11_max_db:.2f} dB  (réflexion statique Zc→ZL)")
print(f"{'─'*55}\n")