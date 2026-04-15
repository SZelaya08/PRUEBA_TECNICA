import streamlit as st
import pandas as pd
import plotly.express as px

##Realice imputacion para las ventas y el stock ya que es mas lógico asumir que no hay valores debido a que son 0. 
##No hay unidades en stock o no hay ventas todavia
##Realice una eliminacion a los registros en los cuales el precio era null
##Debido a que este producto no nos genera ninguna informacion relevante si no sabemos cual es su precio y 
#Podria causar inconsistencias a la hora de revisar las ventas totales con el revenue total.
df = pd.read_excel("Datos_Limpios.xlsx")

st.title("Reporte")
st.write("El revenue ha sido de ", df["TotalVentas"].sum())
## Pie chart para porcentaje de venta de cada categoría
st.title("Porcentaje de cada categoría")
fig = px.pie(df, names = "categoria", values= "ventas")
st.plotly_chart(fig)

##Grafico de barras para revision de porque la carniceria tiene tan poco porcentaje de las ventas.
st.title("Revision de stock por proveedor a cada Categoria")
fig3 = px.bar(df, x="proveedor_id", y = "StockTotal", color = "categoria", barmode="group")
st.plotly_chart(fig3)

##Histograma para representar la cantidad de revenue que se ha conseguido de cada proveedor
st.title("Revenue por proveedor")
fig1 = px.histogram(df, x= "proveedor_id", text_auto=True, title="Proveedores", y="TotalVentas", labels="Proveedor")
fig1.update_layout(
    xaxis_title = "Proveedores",
    yaxis_title = "Ventas"
)
st.plotly_chart(fig1)
##
st.title("Items sobrantes por proveedor")
fig2 = px.bar(df, x="proveedor_id", y= "stock")
st.plotly_chart(fig2)

