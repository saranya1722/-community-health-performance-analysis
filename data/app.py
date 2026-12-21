
import pandas as pd
import streamlit as st
import plotly.express as px

# Dashboard title
st.set_page_config(page_title="Community Health Dashboard",
                   layout="wide")

st.title("Community Health Performance Dashboard")
st.write("Monthly Community Health Data Analysis")

# Load dataset
df = pd.read_csv("data/community_health_data.csv")

# Display dataset
st.subheader("Community Health Data")
st.dataframe(df)

# Key performance indicators
col1, col2, col3 = st.columns(3)

col1.metric("Total Outreach", df["Outreach"].sum())
col2.metric("Total New Clients", df["New_Clients"].sum())
col3.metric("Total Referrals", df["Referrals"].sum())

# Outreach trend
st.subheader("Monthly Outreach Trend")

fig1 = px.line(
    df,
    x="Month",
    y="Outreach",
    markers=True,
    title="Monthly Outreach Growth"
)

st.plotly_chart(fig1, use_container_width=True)

# Referral completion trend
st.subheader("Referral Completion Rate")

fig2 = px.bar(
    df,
    x="Month",
    y="Referral_Completion_Rate",
    title="Monthly Referral Completion (%)"
)

st.plotly_chart(fig2, use_container_width=True)

# Primary care connection trend
st.subheader("Primary Care Connection Rate")

fig3 = px.line(
    df,
    x="Month",
    y="Primary_Care_Connection_Rate",
    markers=True,
    title="Primary Care Connection (%)"
)

st.plotly_chart(fig3, use_container_width=True)
