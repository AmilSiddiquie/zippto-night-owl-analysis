
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Zippto Night Owl Analytics",
    page_icon="🌙",
    layout="wide"
)

st.title("🌙 Zippto Night Owl Analytics")
st.caption("Night-time Delivery Performance | 28 Sep – 22 Nov 2026")

@st.cache_data
def load_data():
    df = pd.read_csv("dashboard_summary_v2.csv")
    df["order_date_ist"] = pd.to_datetime(df["order_date_ist"])
    df["week"] = df["order_date_ist"].dt.to_period("W").astype(str)
    df["hour_band"] = df["order_hour_ist"].apply(
        lambda h: "Night (00–03)" if h < 4
        else "Early Morning (04–05)" if h < 6
        else "Day (06–21)" if h < 22
        else "Late Night (22–23)"
    )
    df["net_revenue"] = (
        (df["total_gmv"] - df["total_discount"]) * 0.22
        + df["total_delivery_fee"]
    )
    df["rider_cost"] = df["total_orders"] * df["order_hour_ist"].apply(
        lambda h: 58 if h < 4 else 42 if h < 6 or h >= 22 else 34
    )
    df["packaging_cost"] = df["total_orders"] * 7
    df["contribution_before_store_cost"] = (
        df["net_revenue"] - df["rider_cost"] - df["packaging_cost"]
    )
    return df

df = load_data()

# Sidebar filters
st.sidebar.header("Dashboard Filters")

cities = sorted(df["city_clean"].dropna().unique())
selected_cities = st.sidebar.multiselect(
    "City", cities, default=cities
)

bands = sorted(df["hour_band"].unique())
selected_bands = st.sidebar.multiselect(
    "Hour Band", bands, default=bands
)

weeks = sorted(df["week"].unique())
selected_weeks = st.sidebar.multiselect(
    "Week", weeks, default=weeks
)

filtered = df[
    df["city_clean"].isin(selected_cities)
    & df["hour_band"].isin(selected_bands)
    & df["week"].isin(selected_weeks)
].copy()

# KPIs
orders = filtered["total_orders"].sum()
gmv = filtered["total_gmv"].sum()
revenue = filtered["net_revenue"].sum()
contribution = filtered["contribution_before_store_cost"].sum()
aov = gmv / orders if orders else 0
margin_per_order = contribution / orders if orders else 0
on_time = (
    filtered["on_time_orders"].sum() / orders * 100
    if orders else 0
)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Delivered Orders", f"{orders:,.0f}")
c2.metric("GMV", f"₹{gmv:,.0f}")
c3.metric("AOV", f"₹{aov:,.2f}")
c4.metric("Net Revenue", f"₹{revenue:,.0f}")

c5, c6, c7 = st.columns(3)
c5.metric("Contribution Before Store Cost", f"₹{contribution:,.0f}")
c6.metric("Contribution / Order", f"₹{margin_per_order:,.2f}")
c7.metric("On-Time Delivery", f"{on_time:.2f}%")

st.divider()

# Navigation
page = st.radio(
    "Select Dashboard Page",
    ["Executive Overview", "Night Operations",
     "Business Insights", "Experiment Analysis"],
    horizontal=True
)

if page == "Executive Overview":
    st.subheader("Executive Overview")

    city_data = filtered.groupby("city_clean", as_index=False).agg(
        Orders=("total_orders", "sum"),
        GMV=("total_gmv", "sum"),
        Revenue=("net_revenue", "sum"),
        Contribution=("contribution_before_store_cost", "sum")
    )

    col1, col2 = st.columns(2)

    with col1:
        fig = px.bar(
            city_data, x="city_clean", y="Orders",
            title="Delivered Orders by City"
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig = px.bar(
            city_data, x="city_clean", y="Contribution",
            title="Contribution Before Store Cost by City"
        )
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Weekly Performance")
    weekly = filtered.groupby("week", as_index=False)["total_orders"].sum()
    fig = px.line(
        weekly, x="week", y="total_orders",
        markers=True, title="Weekly Delivered Orders"
    )
    st.plotly_chart(fig, use_container_width=True)

elif page == "Night Operations":
    st.subheader("Night Operations (00:00–03:59 IST)")

    night = filtered[filtered["order_hour_ist"] < 4]

    city_night = night.groupby("city_clean", as_index=False).agg(
        Orders=("total_orders", "sum"),
        Revenue=("net_revenue", "sum"),
        Contribution=("contribution_before_store_cost", "sum")
    )

    st.dataframe(city_night, use_container_width=True)

    fig = px.bar(
        city_night, x="city_clean", y="Contribution",
        title="Night Contribution by City"
    )
    st.plotly_chart(fig, use_container_width=True)

    hourly = night.groupby("order_hour_ist", as_index=False).agg(
        Orders=("total_orders", "sum"),
        Contribution=("contribution_before_store_cost", "sum")
    )
    fig = px.bar(
        hourly, x="order_hour_ist", y="Orders",
        title="Night Orders by Hour"
    )
    st.plotly_chart(fig, use_container_width=True)

elif page == "Business Insights":
    st.subheader("Business Insights")

    city_data = filtered.groupby("city_clean", as_index=False).agg(
        Orders=("total_orders", "sum"),
        GMV=("total_gmv", "sum"),
        Revenue=("net_revenue", "sum"),
        On_Time_Orders=("on_time_orders", "sum")
    )

    city_data["AOV"] = city_data["GMV"] / city_data["Orders"]
    city_data["On-Time %"] = (
        city_data["On_Time_Orders"] / city_data["Orders"] * 100
    )

    st.dataframe(city_data, use_container_width=True)

    fig = px.scatter(
        city_data, x="Orders", y="AOV",
        size="GMV", color="city_clean",
        title="City Order Volume vs AOV"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Hourly Performance")
    hourly = filtered.groupby("order_hour_ist", as_index=False).agg(
        Orders=("total_orders", "sum"),
        GMV=("total_gmv", "sum")
    )
    fig = px.bar(
        hourly, x="order_hour_ist", y="Orders",
        title="Orders by Hour"
    )
    st.plotly_chart(fig, use_container_width=True)

elif page == "Experiment Analysis":
    st.subheader("Free Delivery Experiment")
    st.info(
        "Experiment results are reported from the validated M4 analysis. "
        "The order summary does not contain experiment-group assignments."
    )

    st.metric("Control Conversion", "21.33%")
    st.metric("Free Delivery Conversion", "21.64%")
    st.metric("Contribution per Assigned Customer – Control", "₹40.30")
    st.metric("Contribution per Assigned Customer – Free Delivery", "₹27.82")

    st.warning(
        "Free delivery increased order frequency but reduced contribution. "
        "A broad rollout is not recommended based on the experiment results."
    )

st.divider()
st.caption(
    "Zippto Night Owl Analytics | Source: Databricks cleaned order data. "
    "Contribution shown before fixed store costs."
)

