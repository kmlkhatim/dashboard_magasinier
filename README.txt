DOSSIER DASHBOARD MAGASINIER
data/          Fichiers Excel sources d'exemple (inventaire, receptions, preparations)
powerquery/    Scripts M (.pq) : coller dans Excel > Requête vide > Éditeur avancé (adapter le chemin)
generate_data.py   Régénère les Excel d'exemple
build_dashboard.py Lit data/*.xlsx, calcule et injecte les données dans template.html -> dashboard.html
template.html  Interface (menu icônes orange, filtres en en-tête, Chart.js animé)
dashboard.html Résultat final : double-clic pour ouvrir (internet requis pour Chart.js)
Mise à jour : remplacer les Excel puis  python build_dashboard.py   (pip install pandas openpyxl)
