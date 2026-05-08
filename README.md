# Optimisation des Matières Premières d'une Pâtisserie
**Programmation Linéaire & Python**

3ème Année — Ingénierie Informatique et Réseaux
Réalisé par : Loufrani Youness & Eljaati Yahya
Encadré par : Abdelati REHA & Yassine SAFSOUF
Année Universitaire 2025-2026

---

## Structure du projet

```
patisserie_optimisation/
├── optimisation.py     # Programme principal
└── README.md           # Ce fichier
```

## Prérequis

```bash
pip install numpy scipy
```

## Lancement

```bash
python optimisation.py
```

## Contenu

### Chapitre 1 — Méthode Graphique
- **Variables** : X1 (Farine), X2 (Sucre)
- **Objectif** : Min Z = X1 + X2
- **Contraintes** : Gâteau, Biscuit, Total production

### Chapitre 2 — Simplexe / Dualité
- **Variables** : X1 (Farine), X2 (Sucre), X3 (Œufs)
- **Objectif** : Min Z = X1 + 1.5 X2 + 2 X3
- Affichage des tableaux du Simplexe étape par étape
- Calcul des variables duales Y1*, Y2*, Y3*
