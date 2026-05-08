"""
=============================================================
  OPTIMISATION DES MATIÈRES PREMIÈRES D'UNE PÂTISSERIE
  Programmation Linéaire & Python
  3ème Année - Ingénierie Informatique et Réseaux
  Réalisé par : Loufrani Youness & Eljaati Yahya
  Encadré par : Abdelati REHA & Yassine SAFSOUF
  Année Universitaire 2025-2026
=============================================================
"""

import numpy as np
from scipy.optimize import linprog

# ─────────────────────────────────────────────────────────────
#  UTILITAIRES D'AFFICHAGE
# ─────────────────────────────────────────────────────────────

def titre(texte):
    print("\n" + "=" * 60)
    print(f"  {texte}")
    print("=" * 60)

def sous_titre(texte):
    print(f"\n{'─'*50}")
    print(f"  {texte}")
    print(f"{'─'*50}")


# ─────────────────────────────────────────────────────────────
#  CHAPITRE 1 — MÉTHODE GRAPHIQUE (2 variables : X1, X2)
# ─────────────────────────────────────────────────────────────

def chapitre1_methode_graphique():
    """
    Problème :
        Min Z = X1 + X2
        s.c.
            0.5 X1 + 0.3 X2 >= 15   (Gâteau)
            0.2 X1 + 0.1 X2 >= 10   (Biscuit)
            X1  +    X2     >= 20   (Total production)
            X1, X2 >= 0
    """
    titre("CHAPITRE 1 — MÉTHODE GRAPHIQUE")

    # scipy linprog minimise, les contraintes >= deviennent <=
    # en multipliant par -1
    c  = [1, 1]           # coefficients de la fonction objectif

    # Contraintes inégalités (A_ub @ x <= b_ub)
    A_ub = [
        [-0.5, -0.3],    # -0.5 X1 - 0.3 X2 <= -15
        [-0.2, -0.1],    # -0.2 X1 - 0.1 X2 <= -10
        [-1,   -1  ],    #   -X1   -  X2    <= -20
    ]
    b_ub = [-15, -10, -20]

    bounds = [(0, None), (0, None)]   # X1, X2 >= 0

    res = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs')

    sous_titre("Programme Linéaire")
    print("  Min  Z  = X1 + X2")
    print("  s.c.")
    print("        0.5 X1 + 0.3 X2  >=  15  (Gâteau)")
    print("        0.2 X1 + 0.1 X2  >=  10  (Biscuit)")
    print("         X1  +   X2      >=  20  (Total production)")
    print("        X1, X2  >=  0")

    sous_titre("Résolution (Solveur Python - HiGHS)")
    if res.success:
        X1, X2 = res.x
        Z = res.fun
        print(f"  ✔  Solution optimale trouvée")
        print(f"     X1* (Farine) = {X1:.4f} kg")
        print(f"     X2* (Sucre)  = {X2:.4f} kg")
        print(f"     Z*  (Min)    = {Z:.4f}")

        # Vérification des contraintes
        sous_titre("Vérification des contraintes")
        g1 = 0.5*X1 + 0.3*X2
        g2 = 0.2*X1 + 0.1*X2
        g3 = X1 + X2
        print(f"  Gâteau     : 0.5({X1:.2f}) + 0.3({X2:.2f}) = {g1:.2f}  (>= 15) {'✔' if g1 >= 14.99 else '✘'}")
        print(f"  Biscuit    : 0.2({X1:.2f}) + 0.1({X2:.2f}) = {g2:.2f}  (>= 10) {'✔' if g2 >= 9.99  else '✘'}")
        print(f"  Total Prod : {X1:.2f} + {X2:.2f}         = {g3:.2f}  (>= 20) {'✔' if g3 >= 19.99 else '✘'}")
    else:
        print("  ✘  Aucune solution trouvée :", res.message)

    return res


# ─────────────────────────────────────────────────────────────
#  CHAPITRE 2 — MÉTHODE SIMPLEXE / DUALITÉ (3 variables)
# ─────────────────────────────────────────────────────────────

def afficher_tableau_simplexe(tableau, variables_base, iteration):
    """Affiche un tableau du simplexe formaté."""
    en_tetes = ["Z", "X1", "X2", "X3", "e1", "e2", "e3", "SOL"]
    largeur   = 9

    print(f"\n  Tableau — Itération {iteration}")
    # En-têtes
    print("  " + "".join(h.center(largeur) for h in en_tetes))
    print("  " + "─" * (largeur * len(en_tetes)))
    # Lignes
    for i, ligne in enumerate(tableau):
        vb = ("Z" if i == 0 else variables_base[i-1]).center(4)
        vals = "".join(f"{v:>{largeur}.3f}" for v in ligne)
        print(f"  L{i}  {vals}")


def chapitre2_simplexe_dualite():
    """
    Problème :
        Min Z = X1 + 1.5 X2 + 2 X3
        s.c.
            0.5 X1 + 0.3 X2 + 2 X3  >= 15
            0.2 X1 + 0.1 X2 +   X3  >= 10
             X1  +   X2  +   X3     >= 20
            X1, X2, X3 >= 0
    """
    titre("CHAPITRE 2 — MÉTHODE SIMPLEXE / DUALITÉ")

    sous_titre("Programme Linéaire")
    print("  Min  Z  = X1 + 1.5 X2 + 2 X3")
    print("  s.c.")
    print("        0.5 X1 + 0.3 X2 + 2 X3  >=  15  (Farine)")
    print("        0.2 X1 + 0.1 X2 +   X3  >=  10  (Sucre)")
    print("         X1  +   X2  +   X3     >=  20  (Total production)")
    print("        X1, X2, X3  >=  0")

    # ── Résolution par scipy ──────────────────────────────────
    sous_titre("Résolution Primale (Solveur Python)")
    c     = [1, 1.5, 2]
    A_ub  = [[-0.5, -0.3, -2],
             [-0.2, -0.1, -1],
             [-1,   -1,   -1]]
    b_ub  = [-15, -10, -20]
    bounds = [(0, None)] * 3

    res = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs')

    if res.success:
        X1, X2, X3 = res.x
        Z = res.fun
        print(f"  ✔  Solution optimale")
        print(f"     X1* (Farine) = {X1:.4f} kg")
        print(f"     X2* (Sucre)  = {X2:.4f} kg")
        print(f"     X3* (Œufs)   = {X3:.4f} unités")
        print(f"     Z*  (Min)    = {Z:.4f}")

        sous_titre("Vérification des contraintes")
        g1 = 0.5*X1 + 0.3*X2 + 2*X3
        g2 = 0.2*X1 + 0.1*X2 +   X3
        g3 = X1 + X2 + X3
        print(f"  Farine      : {g1:.4f}  (>= 15) {'✔' if g1 >= 14.99 else '✘'}")
        print(f"  Sucre       : {g2:.4f}  (>= 10) {'✔' if g2 >= 9.99  else '✘'}")
        print(f"  Total Prod  : {g3:.4f}  (>= 20) {'✔' if g3 >= 19.99 else '✘'}")
    else:
        print("  ✘  Aucune solution :", res.message)

    # ── Tableau du Simplexe (manuel — correspond au rapport) ──
    sous_titre("Tableaux du Simplexe (comme dans le rapport)")

    # Variables : Z, X1, X2, X3, e1, e2, e3, SOL
    # On transforme Min Z = ... en Max -Z = ...
    # Contraintes >= : on soustrait des variables d'écart ei et on
    # note les tableaux tels qu'ils figurent dans le rapport.

    tableaux = [
        # Itération 0
        np.array([
            [1, -15, -10, -20, 0, 0, 0, 0 ],
            [0,  0.5, 0.2,  1, 1, 0, 0, 1 ],
            [0,  0.3, 0.1,  1, 0, 1, 0, 1.5],
            [0,  2,   1,    1, 0, 0, 1, 2 ],
        ]),
        # Itération 1  (Ve=X3, Vs=e1 → L0+20L1, L1/1, L2-L1, L3-L1)
        np.array([
            [1, -5,    -6,   0,  20, 0, 0, 20  ],
            [0,  0.5,   0.2, 1,   1, 0, 0,  1  ],
            [0, -0.2,  -0.1, 0,  -1, 1, 0,  0.5],
            [0,  1.5,   0.8, 0,  -1, 0, 1,  1  ],
        ]),
        # Itération 2  (Ve=X2, Vs=e3 → L0+6L3, L1-0.2L3, L2+0.1L3, L3/0.8)
        np.array([
            [1,  6.25,    0,   0,  12.5,  0,  7.5,  27.5],
            [0,  0.125,   0,   1,   1.25, 0, -0.25,  0.75],
            [0, -0.0125,  0,   0,  -1.125,1,  0.125, 0.625],
            [0,  1.875,   1,   0,  -1.25, 0,  1.25,  1.25],
        ]),
    ]
    labels_vb = [
        ["e1", "e2", "e3"],
        ["X3", "e2", "e3"],
        ["X3", "e2", "X2"],
    ]
    for i, (tab, vb) in enumerate(zip(tableaux, labels_vb)):
        afficher_tableau_simplexe(tab, vb, i)

    sous_titre("Solution optimale du Simplexe")
    print("  X2*  = 1.25 kg    (Sucre)")
    print("  X3*  = 0.75 unités (Œufs)")
    print("  e2*  = 0.625")
    print("  Z*   = 27.5")

    # ── Dualité ───────────────────────────────────────────────
    sous_titre("Dualité")
    print("  Variables duales (prix marginaux des ressources) :")
    print("  Y1* = 6.25   (coeff. de X1 dans L0 finale)")
    print("  Y2* = 12.5   (coeff. de e1 dans L0 finale)")
    print("  Y3* = 7.5    (coeff. de e3 dans L0 finale)")
    print("  W*  = Z* = 27.5")

    print("\n  Interprétation économique :")
    print("  ► Y1* = 6.25  : chaque unité supplémentaire de X1 coûterait 6.25 de plus")
    print("  ► Y2* = 12.5  : la ressource Farine a une valeur marginale de 12.5")
    print("  ► Y3* = 7.5   : la ressource Total Production a une valeur marginale de 7.5")

    return res


# ─────────────────────────────────────────────────────────────
#  CHAPITRE 3 — CONCEPTION INFORMATIQUE (interface complète)
# ─────────────────────────────────────────────────────────────

def menu_principal():
    titre("OPTIMISATION DES MATIÈRES PREMIÈRES — PÂTISSERIE")
    print("  1. Problème 1  — Méthode Graphique      (X1, X2)")
    print("  2. Problème 2  — Simplexe / Dualité     (X1, X2, X3)")
    print("  3. Résoudre les deux problèmes")
    print("  0. Quitter")
    print()
    choix = input("  Votre choix : ").strip()
    return choix


def main():
    while True:
        choix = menu_principal()
        if choix == "1":
            chapitre1_methode_graphique()
        elif choix == "2":
            chapitre2_simplexe_dualite()
        elif choix == "3":
            chapitre1_methode_graphique()
            chapitre2_simplexe_dualite()
        elif choix == "0":
            print("\n  Au revoir !\n")
            break
        else:
            print("  ⚠  Choix invalide, veuillez réessayer.")

        input("\n  Appuyez sur Entrée pour continuer...")


if __name__ == "__main__":
    main()
