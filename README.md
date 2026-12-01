# Dashboard KPI Magasinier & Gestion d'Entrepôt

Tableau de bord interactif dédié au suivi opérationnel d'entrepôt et aux indicateurs clés (KPI) du magasinier : réception, rangement, occupation, fiabilité des stocks et préparation/expédition.

## Périmètre des indicateurs et vues

Le projet couvre les principaux axes de pilotage d'un entrepôt :
* **Cartes KPI** : vue synthétique des indicateurs clés de performance.
* **Carte des entrepôts** : visualisation géographique / par site des entrepôts.
* **Réception & rangement** : suivi des flux entrants et de la mise en stock.
* **Occupation** : suivi du taux d'occupation des emplacements / capacités (`powerquery/occupation.pq`).
* **Fiabilité & gestion des stocks** : suivi de l'exactitude et de la maîtrise des stocks (`powerquery/inventaire.pq`).
* **Préparation & expédition** : suivi des commandes préparées et expédiées (`powerquery/preparations.pq`).

## Structure du projet

* `generate_data.py` : génération des jeux de données sources.
* `data/` : fichiers Excel d'entrée (`inventaire.xlsx`, `receptions.xlsx`, `preparations.xlsx`).
* `powerquery/` : requêtes Power Query (`inventaire.pq`, `occupation.pq`, `preparations.pq`, `receptions.pq`) pour le nettoyage et la transformation des données.
* `build_dashboard.py` : script Python d'assemblage du tableau de bord à partir du modèle et des données.
* `template.html` : gabarit HTML utilisé pour générer le rendu final.
* `dashboard.html` : tableau de bord HTML généré.
* `captures/` : captures d'écran des différentes vues (`Cartes KPI.png`, `Carte des entrepôts.png`, `Réception & rangement.png`, `Fiabilité & gestion des stocks.png`, `Préparation & expédition.png`).
* `README.txt` : notes initiales du projet.

## Utilisation

1. **Générer ou mettre à jour les données** :
   ```bash
   python generate_data.py
