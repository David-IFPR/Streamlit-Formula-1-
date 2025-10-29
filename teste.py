import streamlit as st
import os

st.title("🔍 Verificando arquivos disponíveis")
st.write("Arquivos na pasta atual:", os.listdir())