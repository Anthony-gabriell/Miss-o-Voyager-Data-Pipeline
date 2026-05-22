import pandas as pd

df = pd.read_csv("dados/voyager_raw.csv")
df = df.drop_duplicates()

df["temperatura_celsius"] = df["temperatura_celsius"].fillna(df["temperatura_celsius"].median())

df.drop(df[df["oxigenio_percentual"] > 100].index, inplace=True)
df.drop(df[df["velocidade_kmh"] < 0].index, inplace=True)

df["astronauta"] = df["astronauta"].str.lower().str.strip()

# coluna de fahrenheit
df.eval('temperatura_fahrenheit = temperatura_celsius * 9/5 + 32', inplace=True) # tbm no tinha na bussula, precisei ir atras dessa info

#coluna de status critico
df.eval('status_critico = status_sistema == "critico"', inplace=True)

#agrupar por astronauta e calcular a media de percentual de oxigenio
df.groupby("astronauta")["oxigenio_percentual"].mean()

# agrupar pro status_sistema e contar ocorrencias
df.groupby("status_sistema")["oxigenio_percentual"].count()

# exportação do arquivo em csv limpo, html
df.to_csv("dados/voyager_limpo.csv", index = False)
df.to_html("dados/voyager_limpo.html", index = False)


