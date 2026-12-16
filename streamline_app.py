import streamlit as st
import pandas as pd
import json
import os

st.set_page_config(
    page_title="Market Basket Analysis",
    page_icon="🛒",
    layout="wide"
)

st.title("🛒 Market Basket Analysis Dashboard")
st.write("Product Association Rules and Recommendations using Apriori Algorithm")

st.header("📊 Association Rules")

if os.path.exists("top_20_rules.csv"):
    rules = pd.read_csv("top_20_rules.csv")
    st.dataframe(rules, use_container_width=True)
else:
    st.warning("Association rules file not found.")

st.header("💰 Product Revenue Analysis")

if os.path.exists("product_revenue.csv"):
    revenue = pd.read_csv("product_revenue.csv")
    st.dataframe(revenue, use_container_width=True)
else:
    st.warning("Product revenue file not found.")

st.header("📈 Visualizations")

for file in ["Association_Rules_Graph.png", "market_basket_charts.png"]:
    if os.path.exists(file):
        st.image(file, caption=file, use_container_width=True)

st.success("Market Basket Analysis Dashboard Loaded Successfully!")
