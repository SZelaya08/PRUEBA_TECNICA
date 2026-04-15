import streamlit as st
import pandas as pd
import plotly.express as px

##Realice imputacion para las ventas y el stock ya que es mas lógico asumir que no hay valores debido a que son 0. 
##No hay unidades en stock o no hay ventas todavia
##Realice una eliminacion a los registros en los cuales el precio era null
##Debido a que este producto no nos genera ninguna informacion relevante si no sabemos cual es su precio y 
#Podria causar inconsistencias a la hora de revisar las ventas totales con el revenue total.
df = pd.read_excel("prueba_datos_limpieza.xlsx")
df["ventas"] = df["ventas"].fillna(0) 
df["stock"] = df["stock"].fillna(0)
df = df.dropna(subset=["precio"])
#Se añadieron estos campos para poder realizar algunos graficos y poder visualizar mejor
df["TotalVentas"] = df["ventas"]*df["precio"]
df["StockTotal"] = df["stock"]+df["ventas"]

##Despues realice una imputacion para los datos en blanco para poderlos ver en las graficas y saber aproximadamente cuantos valores me falta.
df["ciudad"] = df["ciudad"].fillna("UNK")
df["proveedor_id"] = df["proveedor_id"].fillna("UNK")

df.to_excel("Datos_Limpios.xlsx", index=False)