"""Génère les fichiers Excel d'exemple (data/). Usage : python generate_data.py"""
import numpy as np, pandas as pd
rng = np.random.default_rng(42)
MOIS = [f"2026-{m:02d}" for m in range(1, 11)]
ZONES = ["Tétouan", "Tanger", "Al Hoceima"]
MAGS = {"Tétouan": ["Youssef B.", "Samira E."], "Tanger": ["Karim A.", "Hind M."], "Al Hoceima": ["Omar T."]}
FOURN = ["Sotherma", "Centrale Danone", "Lesieur Cristal", "Jacob Delafon", "SNEP"]
def mag(z): return rng.choice(MAGS[z])

inv, occ = [], []
for i, m in enumerate(MOIS):
    for z in ZONES:
        cap = {"Tétouan": 1200, "Tanger": 1800, "Al Hoceima": 700}[z]
        occ.append([m, z, cap, int(cap * rng.uniform(.72, .93))])
        for r in range(14):
            th = int(rng.integers(40, 400)); ecart = 0 if rng.random() < .93 + i*.004 else int(rng.integers(-6, 6))
            dem = int(rng.integers(60, 300)); rup = int(dem * rng.uniform(.005, .05) * (1.2 - i*.05))
            val = th * rng.uniform(50, 400)
            inv.append([m, z, mag(z), f"REF-{r+1:03d}", th, th + ecart, dem, rup,
                        round(val * rng.uniform(.9, 1.4), 2), round(val, 2),
                        round(val * rng.uniform(.0005, .004), 2), round(val * rng.uniform(.0003, .003), 2)])
inv = pd.DataFrame(inv, columns=["Mois", "Zone", "Magasinier", "Reference", "Stock_theorique", "Stock_physique",
    "Demandes", "Demandes_en_rupture", "Sorties_MAD", "Stock_moyen_MAD", "Demarque_connue_MAD", "Demarque_inconnue_MAD"])
occ = pd.DataFrame(occ, columns=["Mois", "Zone", "Emplacements_total", "Emplacements_occupes"])

rec = []
for i, m in enumerate(MOIS):
    for z in ZONES:
        for _ in range(12):
            l = int(rng.integers(8, 60)); f = rng.choice(FOURN)
            rec.append([m, z, mag(z), f, l, int(l * rng.uniform(.93, 1)), round(float(rng.gamma(4, 1.6) * (1.1 - i*.03) + 1), 1)])
rec = pd.DataFrame(rec, columns=["Mois", "Zone", "Magasinier", "Fournisseur", "Lignes", "Lignes_conformes", "Delai_mise_en_stock_h"])

prep = []
for i, m in enumerate(MOIS):
    for z in ZONES:
        for _ in range(35):
            l = int(rng.integers(3, 25)); ok = l if rng.random() < .965 + i*.002 else l - int(rng.integers(1, 3))
            prep.append([m, z, mag(z), f"CMD-{rng.integers(10000, 99999)}", l, ok,
                         round(l * rng.uniform(1.2, 2.2) * (1.08 - i*.01), 1), int(rng.random() < .92 + i*.003)])
prep = pd.DataFrame(prep, columns=["Mois", "Zone", "Magasinier", "Commande", "Lignes", "Lignes_sans_erreur", "Duree_min", "Livree_complete_a_temps"])

with pd.ExcelWriter("data/inventaire.xlsx") as w:
    inv.to_excel(w, sheet_name="Inventaire", index=False); occ.to_excel(w, sheet_name="Occupation", index=False)
rec.to_excel("data/receptions.xlsx", sheet_name="Receptions", index=False)
prep.to_excel("data/preparations.xlsx", sheet_name="Preparations", index=False)
print("Fichiers Excel générés dans data/")
