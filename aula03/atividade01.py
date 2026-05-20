import pandas as pd
import numpy as np
import os

os.system ("cls")

df_plan_moveis = pd.read_csv("planilha_moveis.csv")

df_plan_moveis["Valor total"] = (
    df_plan_moveis["Vendidos"] * 
    df_plan_moveis["Preco"]
)

array_valor_total = np.array (df_plan_moveis["Valor total"])

media = np.mean (array_valor_total)
q1 = np.quantile (array_valor_total, 0.25)
q2 = np.quantile (array_valor_total, 0.50)
q3 = np.quantile (array_valor_total, 0.75)

print ('\nSegue abaixo informações requisitadas:')
print (30 * "-")
print (f"A media dos valores é R$:{media:.2f}")
print (f'A faixa dos menores valores de venda é abaixo de R$:{q1:.2f}.')
print (f'O valor determinante para a faixa central é R$:{q2:.2f} no período de análise mencionado.')
print (f'A partir da faixa de valor de R$: {q3:.2f} estão os valores com maior representatividade financeira.')

# faixa dos menores valores de venda

# qual valor apresenta o padrao central das vendas

# a partir de faixa estao os produtos com maior reprensatividade financeira



# print (df_plan_moveis.head())

# array_plan_custos = np.sum(["planilha_moveis.csv"])
