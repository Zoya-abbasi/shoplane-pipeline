
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="ShopLane Analytics",
    page_icon="📊",
    layout="wide"
)

# Custom styling
st.markdown("""
<style>
.stApp {
    background-color: #F4F7FB;
}
h1, h2, h3 {
    color: #172B4D;
}
[data-testid="stMetric"] {
    background: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #E5EAF2;
}
[data-testid="stSidebar"] {
    background-color: #172B4D;
}
[data-testid="stSidebar"] * {
    color: white !important;
}
</style>
""", unsafe_allow_html=True)

# Load data
df = pd.read_csv("data/clean/orders_clean.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

# Sidebar
st.sidebar.title("SHOPLANE")
st.sidebar.caption("SALES ANALYTICS")

st.sidebar.subheader("Dashboard Filters")

cities = st.sidebar.multiselect(
    "Select City",
    sorted(df["city"].unique()),
    default=sorted(df["city"].unique())
)

categories = st.sidebar.multiselect(
    "Select Category",
    sorted(df["category"].unique()),
    default=sorted(df["category"].unique())
)

filtered_df = df[
    (df["city"].isin(cities)) &
    (df["category"].isin(categories))
]

# Header
st.title("ShopLane Analytics Dashboard")
st.caption("E-commerce performance and business insights")

st.divider()

# KPI Cards
total_orders = len(filtered_df)
total_sales = filtered_df["order_value"].sum()
avg_order = filtered_df["order_value"].mean()
total_cities = filtered_df["city"].nunique()

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Orders", f"{total_orders:,}")
c2.metric("Total Sales", f"Rs {total_sales:,.0f}")
c3.metric("Average Order Value", f"Rs {avg_order:,.0f}" if total_orders else "Rs 0")
c4.metric("Cities Covered", total_cities)

st.divider()

# Charts
left, right = st.columns(2)

with left:
    st.subheader("Orders by City")
    city_data = filtered_df["city"].value_counts().reset_index()
    city_data.columns = ["City", "Orders"]

    fig_city = px.bar(
        city_data,
        x="City",
        y="Orders",
        color="Orders",
        color_continuous_scale="Blues",
        template="plotly_white"
    )
    fig_city.update_layout(showlegend=False)
    st.plotly_chart(fig_city, use_container_width=True)

with right:
    st.subheader("Orders by Category")
    category_data = filtered_df["category"].value_counts().reset_index()
    category_data.columns = ["Category", "Orders"]

    fig_category = px.pie(
        category_data,
        names="Category",
        values="Orders",
        hole=0.55,
        template="plotly_white"
    )
    st.plotly_chart(fig_category, use_container_width=True)

# Payment analysis
st.subheader("Payment Methods")

payment_data = filtered_df["payment"].value_counts().reset_index()
payment_data.columns = ["Payment Method", "Orders"]

fig_payment = px.bar(
    payment_data,
    x="Payment Method",
    y="Orders",
    color="Payment Method",
    template="plotly_white"
)
st.plotly_chart(fig_payment, use_container_width=True)

# Sales trend
st.subheader("Daily Sales Trend")

daily_sales = (
    filtered_df.groupby("order_date")["order_value"]
    .sum()
    .reset_index()
)

fig_sales = px.line(
    daily_sales,
    x="order_date",
    y="order_value",
    markers=True,
    template="plotly_white",
    labels={
        "order_date": "Date",
        "order_value": "Sales (Rs)"
    }
)
st.plotly_chart(fig_sales, use_container_width=True)

# Data table
st.subheader("Order Details")
st.dataframe(filtered_df, use_container_width=True, hide_index=True)

st.caption("ShopLane | Data Analysis & Engineering Project")
