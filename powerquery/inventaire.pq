// Power Query (Excel > Données > Obtenir des données > Requête vide > Éditeur avancé)
// Modifiez le chemin ci-dessous.
let
    Source   = Excel.Workbook(File.Contents("C:\dashboard_magasinier\data\inventaire.xlsx"), null, true),
    Tbl      = Source{[Item="Inventaire", Kind="Sheet"]}[Data],
    Entetes  = Table.PromoteHeaders(Tbl, [PromoteAllScalars=true]),
    Types    = Table.TransformColumnTypes(Entetes, {{"Stock_theorique", Int64.Type}, {"Stock_physique", Int64.Type},
               {"Demandes", Int64.Type}, {"Demandes_en_rupture", Int64.Type}, {"Sorties_MAD", type number},
               {"Stock_moyen_MAD", type number}, {"Demarque_connue_MAD", type number}, {"Demarque_inconnue_MAD", type number}}),
    Ecart    = Table.AddColumn(Types, "Ecart", each [Stock_physique] - [Stock_theorique], Int64.Type),
    Exact    = Table.AddColumn(Ecart, "Inventaire_exact", each if [Ecart] = 0 then 1 else 0, Int64.Type),
    Demarque = Table.AddColumn(Exact, "Demarque_totale_MAD", each [Demarque_connue_MAD] + [Demarque_inconnue_MAD], type number)
in
    Demarque
