# 📦 Dashboard KPI Magasinier & Gestion d'Entrepôt

Ce projet propose une solution complète de suivi opérationnel et d'analyse de performance (KPI) pour la gestion d'entrepôt. Le tableau de bord regroupe des indicateurs clés permettant d'optimiser les flux logistiques, de la réception à l'expédition.

---

## 🎯 Aperçu des Vues & Indicateurs

### 1. Cartes KPI Synthetiques

Vue globale permettant d'évaluer d'un coup d'œil les performances générales et les alertes opérationnelles. ![Cartes KPI](https://github.com/kmlkhatim/dashboard_magasinier/blob/main/captures/Cartes%20KPI.png)

### 2. Carte des Entrepôts & Cartographie

Suivi de la géolocalisation et répartition multi-sites des infrastructures d'entreposage. ![Carte des entrepôts](https://github.com/kmlkhatim/dashboard_magasinier/blob/main/captures/Carte%20des%20entrepo%CC%82ts.png)

### 3. Réception & Rangement

Suivi des flux entrants, du temps de déchargement et du contrôle d'entrée en stock. ![Réception et rangement](https://github.com/kmlkhatim/dashboard_magasinier/blob/main/captures/Pre%CC%81paration%20%26%20expe%CC%81dition.png)

### 4. Fiabilité & Gestion des Stocks

Contrôle du taux d'occupation, suivi de l'exactitude des inventaires et écarts de stocks. ![Fiabilité & gestion des stocks](https://github.com/kmlkhatim/dashboard_magasinier/blob/main/captures/Fiabilite%CC%81%20%26%20gestion%20des%20stocks.png)

### 5. Préparation & Expédition

Pilotage de la préparation de commandes (picking), des cadences et du respect des délais d'expédition. ![Préparation & expédition](https://github.com/kmlkhatim/dashboard_magasinier/blob/main/captures/Pre%CC%81paration%20%26%20expe%CC%81dition.png)

---

## 🛠️ Architecture du Projet

```text
dashboard_magasinier/
├── captures/                # Visualisations et captures d'écran des KPI
├── data/                    # Fichiers sources Excel (.xlsx)
│   ├── inventaire.xlsx
│   ├── preparations.xlsx
│   └── receptions.xlsx
├── powerquery/              # Scripts Power Query (.pq) pour le nettoyage ETL
│   ├── inventaire.pq
│   ├── occupation.pq
│   ├── preparations.pq
│   └── receptions.pq
├── build_dashboard.py       # Script d'assemblage du dashboard HTML
├── generate_data.py         # Script Python de génération du jeu de données fictif
├── template.html            # Template HTML / CSS / JS du dashboard
└── dashboard.html           # Rendu final du tableau de bord interactif
```

---

## 🚀 Guide d'Exécution

### 1. Génération des données

Pour regénérer les données d'entrée dans le dossier `data/` :

```bash
python generate_data.py
```

### 2. Transformation (ETL)

Les requêtes contenues dans le dossier `powerquery/` permettent d'automatiser le nettoyage des données sous Excel ou Power BI Desktop.

### 3. Assemblage du Tableau de Bord

Pour générer le fichier interactif final `dashboard.html` à partir du template :

```bash
python build_dashboard.py
```

---

## 👤 Auteur

* **GitHub :** [Votre Profil GitHub](https://github.com/kmlkhatim)
* **LinkedIn :** [Votre Profil LinkedIn](https://linkedin.com/in/kmlkhatim)
