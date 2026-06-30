import streamlit as st
import pandas as pd
import plotly.express as px

# Configuración página
st.set_page_config(
    page_title="Dashboard Citas Médicas",
    layout="wide"
)

# Leer dataset
df = pd.read_csv("citas_medicas.csv")

# Título principal
st.title("🏥 Dashboard de Gestión de Citas Médicas")

st.write("Análisis del comportamiento de citas médicas en hospital de Lima Norte")

# ===============================
# MÉTRICAS PRINCIPALES
# ===============================

total_citas = len(df)
canceladas = (df["estado"] == "Cancelada").sum()
no_asistio = (df["estado"] == "No asistió").sum()

col1, col2, col3 = st.columns(3)

col1.metric("Total de citas", total_citas)
col2.metric("Canceladas", canceladas)
col3.metric("No asistió", no_asistio)

st.divider()

# ===============================
# GRÁFICO BARRAS
# ===============================

st.subheader("📊 Citas por Especialidad")

especialidades = df["especialidad"].value_counts()

fig1 = px.bar(
    x=especialidades.index,
    y=especialidades.values,
    labels={
        "x":"Especialidad",
        "y":"Cantidad"
    },
    title="Especialidades más demandadas"
)

st.plotly_chart(fig1, use_container_width=True)

# ===============================
# GRÁFICO PIE
# ===============================

st.subheader("📌 Estado de las Citas")

fig2 = px.pie(
    df,
    names="estado",
    title="Distribución por estado"
)

st.plotly_chart(fig2, use_container_width=True)

# ===============================
# GRÁFICO POR MES
# ===============================

df["fecha"] = pd.to_datetime(df["fecha"])

df["mes"] = df["fecha"].dt.month

citas_mes = df.groupby("mes").size().reset_index(name="cantidad")

st.subheader("📈 Evolución de Citas por Mes")

fig3 = px.line(
    citas_mes,
    x="mes",
    y="cantidad",
    markers=True,
    title="Cantidad de citas mensuales"
)

st.plotly_chart(fig3, use_container_width=True)

# ===============================
# TABLA DE DATOS
# ===============================

st.subheader("📄 Vista previa del dataset")

st.dataframe(df.head(20))

st.success("Dashboard cargado correctamente")