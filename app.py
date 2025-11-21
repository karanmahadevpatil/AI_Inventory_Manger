# app.py
import streamlit as st
import pandas as pd
import json
from micro_tasks import (
    analyze_stock,
    update_stock,
    predict_shortages,
    reorder_suggestions,
    sell_items
)

st.set_page_config(page_title="AI Inventory Manager", layout="wide", page_icon="📦")

st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #d1f1ff, #ffd9f7);
}
.card {
    background: white;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 4px 10px rgba(0,0,0,0.1);
    margin-bottom: 20px;
}
</style>
""", unsafe_allow_html=True)

st.title("📦 AI Inventory Manager")


# ---------- ANALYZE STOCK ----------
st.markdown("<div class='card'>", unsafe_allow_html=True)
st.header("🔍 Analyze Stock")

if st.button("Analyze Stock"):
    with st.spinner("Analyzing..."):
        result = analyze_stock()
        data = json.loads(result)

        st.subheader("Low Stock Items ")
        if data["low_stock"]:
            df_low = pd.DataFrame(data["low_stock"])
            st.table(df_low)
        else:
            st.info("No low-stock items.")

        st.subheader("Healthy Items")
        if data["healthy_stock"]:
            df_healthy = pd.DataFrame(data["healthy_stock"])
            st.table(df_healthy)

        st.subheader("Observations")
        st.write(data["observations"])

st.markdown("</div>", unsafe_allow_html=True)


# ---------- UPDATE STOCK ----------
st.markdown("<div class='card'>", unsafe_allow_html=True)
st.header("➕ Add / Update Stock")

item = st.text_input("Item Name")
qty = st.number_input("Quantity", min_value=1, value=1)

if st.button("Update Stock"):
    st.success(update_stock(item, qty))

st.markdown("</div>", unsafe_allow_html=True)


# ---------- SELL ITEMS ----------
st.markdown("<div class='card'>", unsafe_allow_html=True)
st.header("🛍️ Sell Items")

sell_item = st.text_input("Item to Sell")
sell_qty = st.number_input("Quantity to Sell", min_value=1, value=1)

if st.button("Sell Item"):
    result = sell_items(sell_item, sell_qty)
    try:
        st.success(json.loads(result))
    except:
        st.warning(result)

st.markdown("</div>", unsafe_allow_html=True)


# ---------- SHORTAGE PREDICTION ----------
st.markdown("<div class='card'>", unsafe_allow_html=True)
st.header("📉 Predict Future Shortages")

if st.button("Predict Shortages"):
    data = json.loads(predict_shortages())
    st.table(pd.DataFrame(data["predictions"]))

st.markdown("</div>", unsafe_allow_html=True)


# ---------- REORDER SUGGESTIONS ----------
st.markdown("<div class='card'>", unsafe_allow_html=True)
st.header("🛒 Reorder Suggestions")

if st.button("Get Reorder Suggestions"):
    data = json.loads(reorder_suggestions())
    st.table(pd.DataFrame(data["reorder"]))

st.markdown("</div>", unsafe_allow_html=True)
