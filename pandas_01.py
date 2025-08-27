import pandas as pd 

tabela = pd.read_excel("Pandas.xlsx")


tabela.loc[tabela["Curso"] == "TDS", "Nota 1"] = tabela["Nota 1"] - 5
tabela.loc[tabela["Curso"] == "TDS", "Nota 2"] = tabela["Nota 2"] - 5

nota_final = (tabela["Nota 1"] + tabela["Nota 2"]) / 2

tabela["Nota Final"] = nota_final

tabela.loc[(tabela["Curso"] == "EM") & (tabela["Nota Final"] >= 5.5), "Conceito"] = "Aprovado"
tabela.loc[(tabela["Curso"] == "EM") & (tabela["Nota Final"] < 5.5), "Conceito"] = "Reprovado"

tabela.loc[(tabela["Curso"] == "TDS") & (tabela["Nota Final"] >= 3), "Conceito"] = "Aprovado"
tabela.loc[(tabela["Curso"] == "TDS") & (tabela["Nota Final"] < 3), "Conceito"] = "Reprovado"

print(tabela)

tabela.to_excel("Pandas.xlsx")