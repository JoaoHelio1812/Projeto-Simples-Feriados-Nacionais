# %%
import requests
import pandas as pd

url = "https://brasilapi.com.br/api/feriados/v1/2025"
response = requests.get(url)
if response.status_code == 200:
    df = pd.DataFrame(response.json())
    df = df.rename(columns={"date": "data",
                    "name": "nome",
                    "type" : "tipo",
                    "weekday" : "dia_semana"})
    df["tipo"] = df["tipo"].replace({"national": "nacional"})
    df["data"] = pd.to_datetime(df["data"]).dt.strftime("%d-%m")

weekday = ["segunda-feira","terça-feira","quarta-feira","quinta-feira","sexta-feira"]
weeksdays_count = 0
weekend_count = 0

days = df["dia_semana"].isin(weekday)

for i in days:
    if i == True:
        weeksdays_count += 1
    else:
        weekend_count += 1

df["util"] = (df["dia_semana"].isin(weekday)).astype(int)
df.to_csv("feriados_nacionais.csv",sep=';',encoding="utf-8-sig",index=False)













# %%
