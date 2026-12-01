let
    Source  = Excel.Workbook(File.Contents("C:\dashboard_magasinier\data\inventaire.xlsx"), null, true),
    Tbl     = Table.PromoteHeaders(Source{[Item="Occupation", Kind="Sheet"]}[Data], [PromoteAllScalars=true]),
    Types   = Table.TransformColumnTypes(Tbl, {{"Emplacements_total", Int64.Type}, {"Emplacements_occupes", Int64.Type}}),
    Taux    = Table.AddColumn(Types, "Taux_occupation", each [Emplacements_occupes] / [Emplacements_total], Percentage.Type)
in
    Taux
