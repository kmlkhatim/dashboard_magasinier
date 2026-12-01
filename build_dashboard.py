"""Lit les fichiers Excel (data/) et produit dashboard.html (template.html + données). Usage : python build_dashboard.py"""
import json, pandas as pd
def rows(f, sh): return json.loads(pd.read_excel(f"data/{f}", sheet_name=sh).to_json(orient="records", force_ascii=False))
DATA = {"inv": rows("inventaire.xlsx", "Inventaire"), "occ": rows("inventaire.xlsx", "Occupation"),
        "rec": rows("receptions.xlsx", "Receptions"), "prep": rows("preparations.xlsx", "Preparations")}
html = open("template.html", encoding="utf-8").read().replace("/*DATA*/null", json.dumps(DATA, ensure_ascii=False))
open("dashboard.html", "w", encoding="utf-8").write(html)
print("dashboard.html généré")
