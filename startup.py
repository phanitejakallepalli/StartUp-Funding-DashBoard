import streamlit as st
import pandas as pd
df = pd.read_csv("startup_funding.csv")
st.sidebar.title("StartUp Funding Analysis")
option = st.sidebar.selectbox("Select a option",["Overall Analysis","Investor","Startup"])
if option == "Overall Analysis":
    st.title("Overall Analysis")
elif option == "Investor":
    st.title("Investor Analysis")
    selected_investor = st.sidebar.selectbox("Select Investor", sorted(df['Investors Name'].dropna().unique().tolist()))
    btn2 = st.sidebar.button("Find Investor")
    if btn2:
        st.title(selected_investor)
        st.dataframe(df[df['Investors Name'] == selected_investor])
elif option == "Startup":
    st.title("Startup Analysis")
    selected_startup = st.sidebar.selectbox("Select StartUp", df['Startup Name'].unique().tolist())
    bt1 = st.sidebar.button("Find StartUp")
    if bt1:
        st.title(selected_startup)
        st.dataframe(df[df['Startup Name'] == selected_startup])
