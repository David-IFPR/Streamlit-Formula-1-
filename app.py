import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


st.set_page_config(page_title="🏎️ Painel F1", layout="wide")


st.title("🏁 Painel Interativo de Fórmula 1")
st.write("Aplicação desenvolvida por **David Hotes**")


@st.cache_data
def carregar_dados():
    try:
        race = pd.read_csv("race.csv") 
        results = pd.read_csv("results.csv")
        drivers = pd.read_csv("drivers.csv")
        constructors = pd.read_csv("constructors.csv")
        seasons = pd.read_csv("seasons.csv")
        return race, results, drivers, constructors, seasons
    except FileNotFoundError as e:
        st.error(f" Arquivo não encontrado: {e.filename}")
        st.stop()


race, results, drivers, constructors, seasons = carregar_dados()


if "year" not in race.columns:
    st.error("A coluna 'year' não foi encontrada em 'race.csv'. Verifique o nome das colunas.")
    st.stop()


ano = st.sidebar.selectbox("📅 Selecione o Ano:", sorted(race["year"].unique(), reverse=True))
races_ano = race[race["year"] == ano]
races_ids = races_ano["raceId"].unique()


results_ano = results[results["raceId"].isin(races_ids)]

df = (
    results_ano
    .merge(drivers, on="driverId", how="left")
    .merge(constructors, on="constructorId", how="left")
)

if not {"forename", "surname", "points"}.issubset(df.columns):
    st.error("As colunas necessárias (forename, surname, points) não foram encontradas. Verifique os CSVs.")
    st.stop()


ranking_pilotos = (
    df.groupby(["forename", "surname"], dropna=False)["points"]
    .sum()
    .reset_index()
)
ranking_pilotos["nome"] = ranking_pilotos["forename"].fillna("") + " " + ranking_pilotos["surname"].fillna("")
ranking_pilotos = ranking_pilotos.sort_values("points", ascending=False).head(10)

col_name = "name" if "name" in df.columns else "constructorRef"
ranking_equipes = (
    df.groupby(col_name)["points"]
    .sum()
    .reset_index()
    .sort_values("points", ascending=False)
    .head(10)
)

st.subheader(f"🏆 Top 10 Pilotos - {ano}")
st.dataframe(ranking_pilotos[["nome", "points"]].reset_index(drop=True))

st.subheader(f"🏭 Top 10 Construtores - {ano}")
st.dataframe(ranking_equipes.reset_index(drop=True))

col1, col2 = st.columns(2)

with col1:
    st.bar_chart(ranking_pilotos.set_index("nome")["points"])

with col2:
    st.bar_chart(ranking_equipes.set_index(col_name)["points"])


st.markdown("---")
st.caption("Desenvolvido como projeto de Ciência de Dados - 2025")