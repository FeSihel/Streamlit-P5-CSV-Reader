# Dia 18: st.file_uploader
# Há um arquivo CSV disponível para teste

import streamlit as st
import pandas as pd

st.title("Leitor de CSV")
file = st.file_uploader("Insira CSV aqui")

if file is not None: # Se não for vazia
    df = pd.read_csv(file)
    st.subheader("DataFrame")
    st.write(df)
    st.subheader("Estatísticas descritivas")
    st.write(df.describe())
else:
    st.info("Ainda sem CSV...")