let
    Source  = Excel.Workbook(File.Contents("C:\dashboard_magasinier\data\preparations.xlsx"), null, true),
    Tbl     = Table.PromoteHeaders(Source{[Item="Preparations", Kind="Sheet"]}[Data], [PromoteAllScalars=true]),
    Types   = Table.TransformColumnTypes(Tbl, {{"Lignes", Int64.Type}, {"Lignes_sans_erreur", Int64.Type}, {"Duree_min", type number}, {"Livree_complete_a_temps", Int64.Type}}),
    Prod    = Table.AddColumn(Types, "Lignes_par_heure", each [Lignes] / ([Duree_min] / 60), type number)
in
    Prod
