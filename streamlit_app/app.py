import streamlit as st
import pandas as pd
import plotly.express as px

# ---------- Page setup ----------
st.set_page_config(page_title="Customer Shopping Behavior Dashboard", layout="wide")

PURPLE = "#5B2A86"
PINK = "#D6389A"

# ---------- Load & clean data (same steps as the Python notebook) ----------
@st.cache_data
def load_data():
    df = pd.read_csv("customer_shopping_behavior.csv")
    df.columns = df.columns.str.lower().str.replace(" ", "_")
    df = df.rename(columns={"purchase_amount_(usd)": "purchase_amount"})
    df["review_rating"] = df.groupby("category")["review_rating"].transform(
        lambda x: x.fillna(x.median())
    )
    df["age_group"] = pd.qcut(
        df["age"], q=4, labels=["Young Adult", "Adult", "Middle-aged", "Senior"]
    )
    return df

df = load_data()

st.title("🛍️ Customer Behavior Dashboard")
st.caption("Python + SQL analysis, now live as an interactive Streamlit app")

# ---------- Sidebar filters (mirrors the Power BI slicers) ----------
st.sidebar.header("Filters")

sub_filter = st.sidebar.multiselect(
    "Subscription Status", options=df["subscription_status"].unique(),
    default=list(df["subscription_status"].unique())
)
gender_filter = st.sidebar.multiselect(
    "Gender", options=df["gender"].unique(), default=list(df["gender"].unique())
)
category_filter = st.sidebar.multiselect(
    "Category", options=df["category"].unique(), default=list(df["category"].unique())
)
shipping_filter = st.sidebar.multiselect(
    "Shipping Type", options=df["shipping_type"].unique(), default=list(df["shipping_type"].unique())
)

fdf = df[
    df["subscription_status"].isin(sub_filter)
    & df["gender"].isin(gender_filter)
    & df["category"].isin(category_filter)
    & df["shipping_type"].isin(shipping_filter)
]

# ---------- KPI row ----------
c1, c2, c3 = st.columns(3)
c1.metric("Number of Customers", f"{len(fdf):,}")
c2.metric("Average Purchase Amount", f"${fdf['purchase_amount'].mean():.2f}" if len(fdf) else "—")
c3.metric("Average Review Rating", f"{fdf['review_rating'].mean():.2f}" if len(fdf) else "—")

st.divider()

# ---------- Row 1: subscription donut, revenue by category, sales by category ----------
col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("% of Customers by Subscription Status")
    sub_counts = fdf["subscription_status"].value_counts().reset_index()
    sub_counts.columns = ["subscription_status", "count"]
    fig = px.pie(sub_counts, names="subscription_status", values="count", hole=0.55,
                 color_discrete_sequence=[PURPLE, "#D9D9D9"])
    fig.update_layout(margin=dict(t=10, b=10, l=10, r=10), showlegend=True)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("Revenue by Category")
    rev_cat = fdf.groupby("category")["purchase_amount"].sum().sort_values(ascending=False).reset_index()
    fig = px.bar(rev_cat, x="category", y="purchase_amount", color_discrete_sequence=[PURPLE])
    fig.update_layout(margin=dict(t=10, b=10, l=10, r=10), yaxis_title="Revenue ($)", xaxis_title="")
    st.plotly_chart(fig, use_container_width=True)

with col3:
    st.subheader("Sales by Category")
    sales_cat = fdf.groupby("category").size().sort_values(ascending=False).reset_index(name="orders")
    fig = px.bar(sales_cat, x="category", y="orders", color_discrete_sequence=[PURPLE])
    fig.update_layout(margin=dict(t=10, b=10, l=10, r=10), yaxis_title="Orders", xaxis_title="")
    st.plotly_chart(fig, use_container_width=True)

# ---------- Row 2: revenue & sales by age group ----------
col4, col5 = st.columns(2)

with col4:
    st.subheader("Revenue by Age Group")
    rev_age = fdf.groupby("age_group", observed=True)["purchase_amount"].sum().reset_index()
    fig = px.bar(rev_age, x="purchase_amount", y="age_group", orientation="h",
                 color_discrete_sequence=[PURPLE])
    fig.update_layout(margin=dict(t=10, b=10, l=10, r=10), xaxis_title="Revenue ($)", yaxis_title="")
    st.plotly_chart(fig, use_container_width=True)

with col5:
    st.subheader("Sales by Age Group")
    sales_age = fdf.groupby("age_group", observed=True).size().reset_index(name="orders")
    fig = px.bar(sales_age, x="orders", y="age_group", orientation="h",
                 color_discrete_sequence=[PURPLE])
    fig.update_layout(margin=dict(t=10, b=10, l=10, r=10), xaxis_title="Orders", yaxis_title="")
    st.plotly_chart(fig, use_container_width=True)

st.divider()
st.caption("Data: 3,900 retail transactions · Built with Python, pandas & Streamlit · "
           "Full project (SQL + Power BI + report) on GitHub: "
           "github.com/ranjeetkumarpro/customer-shopping-behavior-analysis-python-mysql-powerbi")
