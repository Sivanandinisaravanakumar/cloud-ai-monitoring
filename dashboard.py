import streamlit as st
import pandas as pd
import plotly.express as px
import os
import time
from sklearn.ensemble import IsolationForest

# Page config
st.set_page_config(
    page_title="Cloud AI Monitoring Dashboard",
    page_icon="☁️",
    layout="wide"
)

st.title("☁️ Cloud AI Monitoring Dashboard")
st.markdown("Real-time system monitoring with AI anomaly detection")

# File path
DATA_FILE = "realtime_data.csv"


# Load data safely
def load_data():

    if not os.path.exists(DATA_FILE):
        return pd.DataFrame(columns=[
            "timestamp",
            "service_name",
            "cpu_usage",
            "memory_usage",
            "request_count",
            "estimated_cost"
        ])

    df = pd.read_csv(DATA_FILE)

    # Fix missing column names
    if len(df.columns) == 6:
        df.columns = [
            "timestamp",
            "service_name",
            "cpu_usage",
            "memory_usage",
            "request_count",
            "estimated_cost"
        ]

    # Convert timestamp
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")

    return df


df = load_data()

if df.empty:
    st.warning("No data found. Run realtime_data_generator.py first.")
    st.stop()


# =====================
# AI ANOMALY DETECTION
# =====================

features = df[[
    "cpu_usage",
    "memory_usage",
    "request_count",
    "estimated_cost"
]]

model = IsolationForest(
    contamination=0.1,
    random_state=42
)

df["anomaly"] = model.fit_predict(features)

df["anomaly"] = df["anomaly"].map({
    1: "NORMAL",
    -1: "ANOMALY"
})


# =====================
# STATUS BOX
# =====================

latest = df.iloc[-1]

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "CPU Usage (%)",
    f"{latest['cpu_usage']:.2f}"
)

col2.metric(
    "Memory Usage (%)",
    f"{latest['memory_usage']:.2f}"
)

col3.metric(
    "Request Count",
    int(latest["request_count"])
)

col4.metric(
    "Estimated Cost ($)",
    f"{latest['estimated_cost']:.2f}"
)


# =====================
# ALERT BOX
# =====================

if latest["anomaly"] == "ANOMALY":
    st.error("🚨 Anomaly Detected!")
else:
    st.success("✅ System Normal")


# =====================
# CHARTS
# =====================

st.subheader("📊 CPU Usage")

fig_cpu = px.line(
    df,
    x="timestamp",
    y="cpu_usage",
    color="service_name",
    title="CPU Usage Over Time"
)

st.plotly_chart(
    fig_cpu,
    use_container_width=True,
    key="cpu_chart"
)


st.subheader("📊 Memory Usage")

fig_mem = px.line(
    df,
    x="timestamp",
    y="memory_usage",
    color="service_name",
    title="Memory Usage Over Time"
)

st.plotly_chart(
    fig_mem,
    use_container_width=True,
    key="memory_chart"
)


st.subheader("📊 Cost Monitoring")

fig_cost = px.line(
    df,
    x="timestamp",
    y="estimated_cost",
    color="service_name",
    title="Cost Over Time"
)

st.plotly_chart(
    fig_cost,
    use_container_width=True,
    key="cost_chart"
)


# =====================
# DATA TABLE
# =====================

st.subheader("📄 Raw Data")

st.dataframe(df.tail(10))


# =====================
# AUTO REFRESH
# =====================

time.sleep(5)
st.rerun()