
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="Digital Twin Network Monitoring",
    page_icon="🌐",
    layout="wide"
)

# Styling
st.markdown("""
<style>
.stApp {
    background-color: #0e1117;
}
h1 {
    color: #38bdf8;
}
[data-testid="stMetric"] {
    background-color: #1e293b;
    padding: 20px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

st.title("🌐 Digital Twin Network Monitoring System")

st.subheader(
    "Multi-Agent Communication and Edge-Cloud Data Analysis"
)

st.caption(
    "Recorded network measurements | "
    "Educational software demonstration"
)

# Load actual dataset
BASE = Path(__file__).parent

path = BASE / "Implementation_Results" / "processed.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(path)

    df["timestamp"] = pd.to_datetime(
        df["timestamp"], errors="coerce"
    )

    for col in [
        "ping_loss",
        "ping_rttavg",
        "ping_rttmdev"
    ]:
        df[col] = pd.to_numeric(
            df[col], errors="coerce"
        )

    return df.dropna().sort_values(
        "timestamp"
    ).reset_index(drop=True)

if not path.exists():
    st.error("Processed dataset not found.")
    st.stop()

df = load_data()

if df.empty:
    st.error("No valid observations available.")
    st.stop()

# Sidebar
st.sidebar.title("⚙️ Analysis Settings")

start_date = df["timestamp"].min().date()
end_date = df["timestamp"].max().date()

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(start_date, end_date),
    min_value=start_date,
    max_value=end_date
)

if len(date_range) == 2:
    start, end = date_range

    filtered = df[
        (df["timestamp"].dt.date >= start) &
        (df["timestamp"].dt.date <= end)
    ].copy()
else:
    filtered = df.copy()

st.sidebar.write("Data source: Recorded network dataset")
st.sidebar.write("Mode: Historical data analysis")

if filtered.empty:
    st.warning("No records match the selected dates.")
    st.stop()

# Overview
st.header("📊 Network Performance Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Total Measurements",
    f"{len(filtered):,}"
)

c2.metric(
    "Average Latency",
    f"{filtered['ping_rttavg'].mean():.2f}"
)

c3.metric(
    "Mean Packet Loss",
    f"{filtered['ping_loss'].mean():.2f}"
)

c4.metric(
    "Average RTT Variability",
    f"{filtered['ping_rttmdev'].mean():.2f}"
)

st.caption(
    "Measurement values retain their original dataset units."
)

# Conceptual architecture
st.header("🏗️ Software Architecture")

st.graphviz_chart("""
digraph {
    rankdir=LR;
    node [shape=box, style=filled,
          fillcolor=lightblue];

    Dataset [label="Recorded Network Dataset"];
    Processing [label="Data Processing"];
    Analysis [label="Network Analysis"];
    Twin [label="Virtual Network State"];
    Dashboard [label="Monitoring Dashboard"];

    Dataset -> Processing;
    Processing -> Analysis;
    Analysis -> Twin;
    Twin -> Dashboard;
}
""")

st.caption(
    "Conceptual software architecture for historical "
    "network monitoring."
)

# Latency analysis
st.header("📈 Network Latency Analysis")

timeline = (
    filtered.groupby("timestamp", as_index=False)
    [["ping_rttavg", "ping_loss", "ping_rttmdev"]]
    .mean()
)

fig1 = px.line(
    timeline,
    x="timestamp",
    y="ping_rttavg",
    title="Average Round-Trip Latency Over Time"
)

st.plotly_chart(fig1, use_container_width=True)

fig2 = px.histogram(
    filtered,
    x="ping_rttavg",
    nbins=50,
    title="Latency Distribution"
)

st.plotly_chart(fig2, use_container_width=True)

# Packet loss analysis
st.header("📉 Packet Loss Analysis")

fig3 = px.line(
    timeline,
    x="timestamp",
    y="ping_loss",
    title="Mean Recorded Packet Loss Over Time"
)

st.plotly_chart(fig3, use_container_width=True)

fig4 = px.histogram(
    filtered,
    x="ping_loss",
    title="Packet Loss Distribution"
)

st.plotly_chart(fig4, use_container_width=True)

# RTT variability
st.header("📡 Network Variability Analysis")

fig5 = px.line(
    timeline,
    x="timestamp",
    y="ping_rttmdev",
    title="Round-Trip Latency Variability Over Time"
)

st.plotly_chart(fig5, use_container_width=True)

fig6 = px.scatter(
    filtered,
    x="ping_rttavg",
    y="ping_rttmdev",
    color="ping_loss",
    title="Latency vs RTT Variability"
)

st.plotly_chart(fig6, use_container_width=True)

# Historical data replay
st.header("🖥️ Virtual Network State Replay")

st.write(
    "Explore individual recorded network observations "
    "using the historical replay slider."
)

replay = filtered.reset_index(drop=True)

if len(replay) > 1:
    position = st.slider(
        "Select Recorded Observation",
        0,
        len(replay) - 1,
        0
    )
else:
    position = 0

record = replay.iloc[position]

st.write("Recorded Timestamp:", str(record["timestamp"]))

a, b, c = st.columns(3)

a.metric(
    "Recorded Latency",
    f"{record['ping_rttavg']:.3f}"
)

b.metric(
    "Recorded Packet Loss",
    f"{record['ping_loss']:.3f}"
)

c.metric(
    "Recorded RTT Variability",
    f"{record['ping_rttmdev']:.3f}"
)

st.progress((position + 1) / len(replay))

st.caption(
    f"Observation {position + 1} of {len(replay):,}"
)

st.info(
    "This module replays actual historical measurements. "
    "It is not a live drone telemetry system."
)

# Correlation analysis
st.header("📊 Network Parameter Correlation")

parameters = [
    "ping_loss",
    "ping_rttavg",
    "ping_rttmdev"
]

correlation = filtered[parameters].corr()

fig7 = px.imshow(
    correlation,
    text_auto=".2f",
    color_continuous_scale="RdBu_r",
    zmin=-1,
    zmax=1,
    title="Network Measurement Correlation Matrix"
)

st.plotly_chart(fig7, use_container_width=True)

# Statistics
st.header("📋 Statistical Analysis")

st.dataframe(
    filtered[parameters].describe(),
    use_container_width=True
)

# Dataset
st.header("📁 Actual Network Dataset")

st.dataframe(
    filtered,
    use_container_width=True
)

st.download_button(
    "Download Filtered Network Dataset",
    filtered.to_csv(index=False),
    file_name="filtered_network_data.csv",
    mime="text/csv"
)

# Software verification
st.header("✅ Software and Data Verification")

checks = {
    "Dataset contains observations": len(filtered) > 0,
    "Timestamps are valid": filtered["timestamp"].notna().all(),
    "Latency values are non-negative":
        filtered["ping_rttavg"].ge(0).all(),
    "Packet loss values are non-negative":
        filtered["ping_loss"].ge(0).all(),
    "RTT variability is non-negative":
        filtered["ping_rttmdev"].ge(0).all(),
    "Replay record is accessible":
        0 <= position < len(replay)
}

validation = pd.DataFrame({
    "Verification Check": list(checks.keys()),
    "Result": [
        "PASS" if result else "FAIL"
        for result in checks.values()
    ]
})

st.dataframe(
    validation,
    hide_index=True,
    use_container_width=True
)

passed = sum(bool(result) for result in checks.values())

st.metric(
    "Verification Checks Passed",
    f"{passed}/{len(checks)}"
)

st.download_button(
    "Download Verification Results",
    validation.to_csv(index=False),
    file_name="dashboard_validation.csv",
    mime="text/csv"
)

# Implementation summary
st.header("🔬 Implementation Summary")

st.info("""
- Actual recorded network dataset.
- Interactive network performance dashboard.
- Historical measurement replay.
- Latency and packet loss analysis.
- RTT variability analysis.
- Correlation and statistical analysis.
- Software and data consistency verification.
- Downloadable datasets and verification results.
""")

st.warning(
    "This implementation demonstrates historical network "
    "monitoring. It does not implement live drone control, "
    "swarm coordination, collision avoidance or physical "
    "engineering validation."
)

st.markdown("---")

st.markdown("""
**Digital Twin and AI-Assisted Control of Drone Systems,
Multi-Drone Swarms and Edge-Cloud Architecture**

India Space Lab Internship Project

Roshni Jaipal

RV Institute of Technology and Management
""")
