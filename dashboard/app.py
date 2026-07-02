import sqlite3
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database" / "customer_segmentation.db"

st.set_page_config(
    page_title="SQL Customer Segmentation RFM Dashboard",
    page_icon="👥",
    layout="wide"
)

@st.cache_data
def load_data():
    conn = sqlite3.connect(DB_PATH)

    query = """
    WITH rfm AS (
        SELECT
            c.customer_id,
            c.customer_name,
            c.city,
            c.state,
            CAST(julianday('now') - julianday(MAX(o.order_date)) AS INTEGER) AS recency_days,
            COUNT(o.order_id) AS frequency,
            ROUND(SUM(o.order_amount), 2) AS monetary_value
        FROM customers c
        JOIN orders o ON c.customer_id = o.customer_id
        WHERE o.order_status = 'Delivered'
        GROUP BY c.customer_id, c.customer_name, c.city, c.state
    )
    SELECT
        *,
        CASE
            WHEN recency_days <= 60 AND frequency >= 5 AND monetary_value >= 200000 THEN 'VIP Customer'
            WHEN recency_days <= 90 AND frequency >= 3 THEN 'Loyal Customer'
            WHEN recency_days > 180 AND frequency >= 3 THEN 'At Risk Customer'
            WHEN recency_days > 365 THEN 'Lost Customer'
            ELSE 'Regular Customer'
        END AS customer_segment
    FROM rfm;
    """

    df = pd.read_sql_query(query, conn)
    conn.close()
    return df


df = load_data()

st.title("👥 Advanced SQL Customer Segmentation & RFM Analytics Dashboard")
st.caption("Customer segmentation dashboard using SQL RFM analysis, SQLite, Python, Pandas, Plotly and Streamlit.")

st.sidebar.header("🔎 Filters")

state_filter = st.sidebar.multiselect(
    "Select State",
    sorted(df["state"].unique()),
    default=sorted(df["state"].unique())
)

segment_filter = st.sidebar.multiselect(
    "Select Customer Segment",
    sorted(df["customer_segment"].unique()),
    default=sorted(df["customer_segment"].unique())
)

filtered_df = df[
    (df["state"].isin(state_filter)) &
    (df["customer_segment"].isin(segment_filter))
]

total_customers = filtered_df["customer_id"].nunique()
total_revenue = filtered_df["monetary_value"].sum()
avg_customer_value = filtered_df["monetary_value"].mean()
avg_frequency = filtered_df["frequency"].mean()
avg_recency = filtered_df["recency_days"].mean()

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Customers", f"{total_customers:,}")
col2.metric("Total Revenue", f"₹{total_revenue:,.0f}")
col3.metric("Avg Customer Value", f"₹{avg_customer_value:,.0f}")
col4.metric("Avg Frequency", f"{avg_frequency:.2f}")
col5.metric("Avg Recency Days", f"{avg_recency:.0f}")

st.divider()

col6, col7 = st.columns(2)

segment_count = filtered_df["customer_segment"].value_counts().reset_index()
segment_count.columns = ["customer_segment", "customer_count"]

fig1 = px.pie(
    segment_count,
    names="customer_segment",
    values="customer_count",
    title="Customer Segment Distribution"
)
col6.plotly_chart(fig1, use_container_width=True)

segment_revenue = filtered_df.groupby("customer_segment", as_index=False)["monetary_value"].sum()
fig2 = px.bar(
    segment_revenue,
    x="customer_segment",
    y="monetary_value",
    title="Revenue by Customer Segment"
)
col7.plotly_chart(fig2, use_container_width=True)

col8, col9 = st.columns(2)

state_revenue = filtered_df.groupby("state", as_index=False)["monetary_value"].sum()
fig3 = px.bar(
    state_revenue,
    x="state",
    y="monetary_value",
    title="State-wise Customer Revenue"
)
col8.plotly_chart(fig3, use_container_width=True)

fig4 = px.scatter(
    filtered_df,
    x="frequency",
    y="monetary_value",
    size="monetary_value",
    color="customer_segment",
    hover_name="customer_name",
    title="RFM Scatter: Frequency vs Monetary Value"
)
col9.plotly_chart(fig4, use_container_width=True)

st.divider()

col10, col11 = st.columns(2)

top_customers = filtered_df.sort_values("monetary_value", ascending=False).head(10)

fig5 = px.bar(
    top_customers,
    x="monetary_value",
    y="customer_name",
    orientation="h",
    title="Top 10 Customers by Lifetime Value"
)
col10.plotly_chart(fig5, use_container_width=True)

recency_segment = filtered_df.groupby("customer_segment", as_index=False)["recency_days"].mean()
fig6 = px.bar(
    recency_segment,
    x="customer_segment",
    y="recency_days",
    title="Average Recency by Segment"
)
col11.plotly_chart(fig6, use_container_width=True)

st.divider()

st.subheader("📌 Business Insights")

if not filtered_df.empty:
    best_segment = segment_revenue.sort_values("monetary_value", ascending=False).iloc[0]
    highest_state = state_revenue.sort_values("monetary_value", ascending=False).iloc[0]
    vip_count = filtered_df[filtered_df["customer_segment"] == "VIP Customer"]["customer_id"].nunique()
    risk_count = filtered_df[filtered_df["customer_segment"] == "At Risk Customer"]["customer_id"].nunique()

    st.success(f"Highest revenue segment: {best_segment['customer_segment']} with ₹{best_segment['monetary_value']:,.0f}.")
    st.info(f"Top revenue state: {highest_state['state']} with ₹{highest_state['monetary_value']:,.0f}.")
    st.warning(f"VIP customers identified: {vip_count}. At-risk customers identified: {risk_count}.")

st.subheader("🧾 Customer RFM Data")
st.dataframe(filtered_df.sort_values("monetary_value", ascending=False), use_container_width=True)

st.download_button(
    label="⬇️ Download Customer Segmentation Data",
    data=filtered_df.to_csv(index=False),
    file_name="customer_segmentation_rfm_data.csv",
    mime="text/csv"
)