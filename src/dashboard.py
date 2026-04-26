import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine

# conexão correta com a senha real
engine = create_engine(
    "postgresql+psycopg2://postgres:211273@localhost:5432/iot_db"
)


def load_data(view_name):
    return pd.read_sql(
        f"SELECT * FROM {view_name}",
        engine
    )


st.title("Dashboard IoT - Monitoramento de Temperatura")

# gráfico 1
df1 = load_data("avg_temp_por_dispositivo")
st.header("Média de temperatura por dispositivo")
st.plotly_chart(
    px.bar(df1, x="device_id", y="avg_temp")
)

# gráfico 2
df2 = load_data("leituras_in_out")
st.header("Leituras internas e externas")
st.plotly_chart(
    px.pie(df2, names="location_status", values="total")
)

# gráfico 3
df3 = load_data("temp_max_min_por_dia")
st.header("Temperatura máxima e mínima por dia")
st.plotly_chart(
    px.line(df3, x="data", y=["temp_max", "temp_min"])
)