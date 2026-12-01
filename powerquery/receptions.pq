let
    Source  = Excel.Workbook(File.Contents("C:\dashboard_magasinier\data\receptions.xlsx"), null, true),
    Tbl     = Table.PromoteHeaders(Source{[Item="Receptions", Kind="Sheet"]}[Data], [PromoteAllScalars=true]),
    Types   = Table.TransformColumnTypes(Tbl, {{"Lignes", Int64.Type}, {"Lignes_conformes", Int64.Type}, {"Delai_mise_en_stock_h", type number}}),
    Conf    = Table.AddColumn(Types, "Taux_conformite", each [Lignes_conformes] / [Lignes], Percentage.Type)
in
    Conf
