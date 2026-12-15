"""
generate_figures.py

Génère toutes les figures pédagogiques utilisées dans TD1.qmd (radar RaCoVa).

Usage :
    python3 generate_figures.py

Les figures sont écrites dans le dossier ./figures/ (créé si besoin), avec les
noms attendus par TD1.qmd :
    - geometrie_doppler.png
    - schema_bloc_global.png
    - melangeur_bloc.png
    - spectre_exemple_OL.png

Dépendances : matplotlib (pip install matplotlib)
"""

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle, Circle, FancyBboxPatch

# ---------------------------------------------------------------------------
# Configuration générale
# ---------------------------------------------------------------------------
OUTPUT_DIR = "figures"
DPI = 170
plt.rcParams["font.size"] = 12


def box(ax, x, y, w, h, text, color="#eaeaf2", fontsize=11, edge="black"):
    """Dessine une boîte arrondie avec texte centré (pour les schémas-blocs)."""
    r = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.04,rounding_size=0.08",
        facecolor=color, edgecolor=edge, linewidth=1.5, zorder=3,
    )
    ax.add_patch(r)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
            fontsize=fontsize, zorder=4)


def arrow(ax, x0, y0, x1, y1, color="black"):
    """Dessine une flèche entre deux points (pour relier les boîtes)."""
    ax.add_patch(FancyArrowPatch(
        (x0, y0), (x1, y1), arrowstyle="-|>",
        mutation_scale=14, color=color, lw=1.6, zorder=2,
    ))


# ---------------------------------------------------------------------------
# Figure 1 : géométrie radar / cible (effet Doppler)
# ---------------------------------------------------------------------------
def make_geometrie_doppler(path):
    fig, ax = plt.subplots(figsize=(8, 3.2))
    ax.set_xlim(0, 10)
    ax.set_ylim(-1.5, 2.5)
    ax.axis("off")

    # Radar
    ax.add_patch(Rectangle((0.3, -0.4), 1.0, 0.8,
                            facecolor="#4c72b0", edgecolor="black", zorder=3))
    ax.text(0.8, -1.0, "Radar", ha="center", fontsize=12, fontweight="bold")

    # Axe de propagation
    ax.annotate("", xy=(9.5, 0), xytext=(1.3, 0),
                arrowprops=dict(arrowstyle="-", color="gray", lw=1, linestyle="--"))

    # Cible à t = 0
    tx0 = 4.0
    ax.add_patch(Circle((tx0, 0), 0.35, facecolor="#c44e52", edgecolor="black", zorder=3))
    ax.text(tx0, -1.0, "Cible à $t=0$\nposition $L_0$", ha="center", fontsize=11)

    # Cible à t (après déplacement)
    tx1 = 8.2
    ax.add_patch(Circle((tx1, 0), 0.35, facecolor="#c44e52", alpha=0.4,
                         edgecolor="black", zorder=3))
    ax.text(tx1, -1.0, "Cible à $t$\nposition $L = L_0+Vt$", ha="center", fontsize=11)

    # Vecteur vitesse V
    ax.annotate("", xy=(tx1 - 0.5, 1.0), xytext=(tx0 + 0.5, 1.0),
                arrowprops=dict(arrowstyle="->", color="#c44e52", lw=2))
    ax.text((tx0 + tx1) / 2, 1.3, "$V$ (vitesse radiale)",
            ha="center", color="#c44e52", fontsize=12)

    # Onde émise
    ax.annotate("", xy=(tx0 - 0.4, 0.55), xytext=(1.4, 0.55),
                arrowprops=dict(arrowstyle="->", color="#4c72b0", lw=1.8))
    ax.text((1.4 + tx0) / 2, 0.75, "$V_e(t)$ émis à $f_e$",
            color="#4c72b0", ha="center", fontsize=11)

    # Onde reçue (écho)
    ax.annotate("", xy=(1.4, -0.55), xytext=(tx0 - 0.4, -0.55),
                arrowprops=dict(arrowstyle="->", color="#55a868", lw=1.8))
    ax.text((1.4 + tx0) / 2, -0.75, "$V_r(t)$ reçu à $f_r$",
            color="#55a868", ha="center", fontsize=11)

    plt.tight_layout()
    plt.savefig(path, dpi=DPI, transparent=True)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Figure 2 : schéma-bloc global du radar RaCoVa
# ---------------------------------------------------------------------------
def make_schema_bloc_global(path):
    fig, ax = plt.subplots(figsize=(9.5, 4.2))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6)
    ax.axis("off")

    # Émetteur
    box(ax, 0.3, 3.6, 2.0, 1.0, "Émetteur\n(VCO)", color="#cfe0f3")

    # Antenne Tx (symbole triangulaire)
    ax.plot([2.6, 3.1], [4.5, 5.3], color="black", lw=1.5)
    ax.plot([3.1, 3.6], [5.3, 4.5], color="black", lw=1.5)
    ax.text(3.1, 5.5, "Ant. Tx", ha="center", fontsize=10)

    # Cible
    box(ax, 6.6, 4.6, 1.6, 0.8, "Cible\n(vitesse V)", color="#f2cccc")

    # Antenne Rx
    ax.plot([2.6, 3.1], [1.9, 1.1], color="black", lw=1.5)
    ax.plot([3.1, 3.6], [1.1, 1.9], color="black", lw=1.5)
    ax.text(3.1, 0.85, "Ant. Rx", ha="center", fontsize=10)

    # Récepteur / mélangeur
    box(ax, 0.3, 1.4, 2.0, 1.0, "Récepteur\n(mélangeur)", color="#cfe0f3")

    # Trajet émission / écho
    arrow(ax, 2.3, 4.1, 6.6, 4.9, color="#4c72b0")
    ax.text(4.3, 4.75, "$f_e$", color="#4c72b0", fontsize=12)
    arrow(ax, 6.9, 4.6, 2.3, 2.0, color="#55a868")
    ax.text(4.6, 2.9, "$f_r$", color="#55a868", fontsize=12)

    # Chaîne de traitement
    box(ax, 3.4, 1.4, 2.0, 1.0, "Filtrage FI\n(mélangeur)", color="#d9ead3")
    arrow(ax, 2.3, 1.9, 3.4, 1.9)

    box(ax, 6.1, 1.4, 2.0, 1.0, "Clé SDR\n(détecteur vidéo)", color="#fff2cc")
    arrow(ax, 5.4, 1.9, 6.1, 1.9)

    box(ax, 8.8, 1.4, 2.2, 1.0, "Traitement\nnumérique -> V", color="#f4cccc")
    arrow(ax, 8.1, 1.9, 8.8, 1.9)

    ax.text(6.0, 0.2, "Chaîne complète : de l'écho radar à la vitesse mesurée",
            ha="center", fontsize=11, style="italic", color="#555555")

    plt.tight_layout()
    plt.savefig(path, dpi=DPI, transparent=True)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Figure 3 : bloc mélangeur (OL / RF / FI)
# ---------------------------------------------------------------------------
def make_melangeur_bloc(path):
    fig, ax = plt.subplots(figsize=(7, 3.6))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis("off")

    # Symbole du mélangeur : cercle barré d'une croix
    cx, cy, r = 5.0, 3.0, 0.7
    ax.add_patch(Circle((cx, cy), r, facecolor="white", edgecolor="black", lw=2, zorder=3))
    ax.plot([cx - r * 0.6, cx + r * 0.6], [cy - r * 0.6, cy + r * 0.6],
            color="black", lw=1.8, zorder=4)
    ax.plot([cx - r * 0.6, cx + r * 0.6], [cy + r * 0.6, cy - r * 0.6],
            color="black", lw=1.8, zorder=4)
    ax.text(cx, cy - 1.15, "Mélangeur", ha="center", fontsize=12, fontweight="bold")

    arrow_style = dict(arrowstyle="-|>", mutation_scale=14, color="black", lw=1.6)

    # Entrée OL (haut gauche)
    ax.add_patch(FancyArrowPatch((1.0, 5.0), (cx - r * 0.75, cy + r * 0.75), **arrow_style))
    ax.text(1.0, 5.3, "OL : $V_{OL}(t)=\\alpha V_e(t)$\n$f_{OL}=f_e$", fontsize=10)

    # Entrée RF (bas gauche)
    ax.add_patch(FancyArrowPatch((1.0, 1.0), (cx - r * 0.75, cy - r * 0.75), **arrow_style))
    ax.text(1.0, 0.55, "RF : $V_{RF}(t)=\\beta V_r(t)$\n$f_{RF}=f_r$ (écho Doppler)", fontsize=10)

    # Sortie FI (droite)
    ax.add_patch(FancyArrowPatch((cx + r, cy), (9.3, cy), **arrow_style))
    ax.text(8.0, cy + 0.4, "FI : $V_{FI}(t)$", fontsize=11, ha="center")
    ax.text(8.0, cy - 0.55, "$f_{FI}=|f_{OL}-f_{RF}|$\n(bande limitée à 700 MHz)",
            fontsize=9.5, ha="center")

    plt.tight_layout()
    plt.savefig(path, dpi=DPI, transparent=True)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Figure 4 : exemple de spectre à une raie (gabarit pour le signal OL)
# ---------------------------------------------------------------------------
def make_spectre_exemple_OL(path):
    fig, ax = plt.subplots(figsize=(7, 3.2))
    f0 = 2.45  # GHz
    p0 = 7     # dBm

    ax.stem([f0], [p0], basefmt=" ", linefmt="#4c72b0", markerfmt="o")
    ax.set_xlim(2.0, 2.9)
    ax.set_ylim(-25, 12)
    ax.set_xlabel("Fréquence (GHz)")
    ax.set_ylabel("Puissance (dBm)")
    ax.set_title("Exemple de représentation attendue : spectre du signal OL")
    ax.annotate(f"$f_{{OL}}=2.45$ GHz\n$P_{{OL}}=+{p0}$ dBm", xy=(f0, p0),
                xytext=(f0 + 0.12, p0 + 1), fontsize=10,
                arrowprops=dict(arrowstyle="->", color="gray"))
    ax.axhline(0, color="gray", lw=0.8)
    ax.grid(alpha=0.3)

    plt.tight_layout()
    plt.savefig(path, dpi=DPI, transparent=True)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Point d'entrée
# ---------------------------------------------------------------------------
FIGURES = {
    "geometrie_doppler.png": make_geometrie_doppler,
    "schema_bloc_global.png": make_schema_bloc_global,
    "melangeur_bloc.png": make_melangeur_bloc,
    "spectre_exemple_OL.png": make_spectre_exemple_OL,
}


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for filename, builder in FIGURES.items():
        path = os.path.join(OUTPUT_DIR, filename)
        builder(path)
        print(f"[OK] {path}")


if __name__ == "__main__":
    main()
