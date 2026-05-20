import pandas as pd
import numpy as np
import os

os.system ("cls")

df_plan_custos = pd.read_csv("planilha_de_custos.csv")
print (df_plan_custos.head())

print ("\n Dados Obtidos")
print (45 * "=")
print (df_plan_custos.head())

df_plan_custos["Custo Total (R$)"] = (
    df_plan_custos["Preco de Compra (R$)"] + 
    (df_plan_custos["Preco de Compra (R$)"] * df_plan_custos["Imposto (%)"] / 100) +
    df_plan_custos ["Frete (R$)"] +
    df_plan_custos ["Taxa Operacional (R$)"]
    )

print (df_plan_custos.head())

# transformou no array

array_custo_total = np.array(df_plan_custos["Custo Total (R$)"])

media = np.mean(array_custo_total)
print (f'Media do custo dos produtos é: {media:.2f}')

mediana = np.median(array_custo_total)
print (f'Mediana do custo dos produtos é: {mediana:.2f}')

#------------------
#quartil

q1 = np.quantile(array_custo_total, 0.25)
q2 = np.quantile(array_custo_total, 0.50)
q3 = np.quantile(array_custo_total, 0.75)

print ('\n Medidas de Posicao')
print (30 * "-")
print (f'q1 = [{q1:.2f}]')
print (f'q2 = [{q2:.2f}]')
print (f'q3 = [{q3:.2f}]')