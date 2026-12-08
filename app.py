
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# ---------------------------------------
# 1. PAGE CONFIGURATION
# ---------------------------------------

st.set_page_config(
    page_title="Care Transition Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("Care Transition Analytics")
st.subheader("Efficiency & Placement Outcome Monitoring")

st.caption(
    "Unified Mentor | Data Science Internship Project"
)

st.divider()
# ---------------------------------------
# PROFESSIONAL DASHBOARD STYLING
# ---------------------------------------

st.markdown("""
<style>

    /* Main background */
    .stApp {
        background-color: #F4F7FB;
    }

    /* Main content spacing */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    /* Dashboard title */
    h1 {
        color: #17365D !important;
        font-weight: 750 !important;
        letter-spacing: -0.5px;
    }

    /* Section headings */
    h2, h3 {
        color: #17365D !important;
        font-weight: 650 !important;
    }

    /* Subtitle */
    [data-testid="stCaptionContainer"] {
        color: #64748B;
    }

    /* Metric cards */
    [data-testid="stMetric"] {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
    }

    [data-testid="stMetricLabel"] {
        color: #64748B;
        font-weight: 600;
    }

    [data-testid="stMetricValue"] {
        color: #17365D;
        font-weight: 750;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #EAF0F8;
    }

    /* Chart containers */
    [data-testid="stPlotlyChart"] {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 10px;
    }

    /* Divider */
    hr {
        border-color: #DCE4EF;
    }

</style>
""", unsafe_allow_html=True)

# ---------------------------------------
# 2. LOAD DATASET
# ---------------------------------------

@st.cache_data
def load_data():
    df = pd.read_csv("UAC_Cleaned_Dataset.csv")
    df["Date"] = pd.to_datetime(df["Date"])
    df = df.sort_values("Date").reset_index(drop=True)

    # KPI 1: Transfer Efficiency Ratio
    df["Transfer_Efficiency"] = (
        df["Transferred"].div(df["CBP_Custody"].replace(0, np.nan)) * 100
    )

    # KPI 2: Discharge Effectiveness
    df["Discharge_Effectiveness"] = (
        df["Discharged"].div(df["HHS_Care"].replace(0, np.nan)) * 100
    )

    # KPI 3: Pipeline Throughput
    df["Pipeline_Throughput"] = (
    df["Discharged"]
    .div(df["Apprehended"].replace(0, np.nan)) * 100
    )

    # KPI 4: Backlog Accumulation Rate
    df["Total_Backlog"] = df["CBP_Custody"] + df["HHS_Care"]

    df["Total_Backlog_Change"] = df["Total_Backlog"].diff()

    df["Backlog_Accumulation_Rate"] = (
        df["Total_Backlog_Change"]
        .div(df["Total_Backlog"].shift(1)) * 100
    )

    # KPI 5: Outcome Stability Score
    df["Discharge_Rolling_Average"] = (
        df["Discharged"].rolling(window=30).mean()
    )

    df["Discharge_Rolling_Std"] = (
        df["Discharged"].rolling(window=30).std()
    )

    df["Discharge_CV"] = (
        df["Discharge_Rolling_Std"]
        .div(df["Discharge_Rolling_Average"]) * 100
    )

    df["Outcome_Stability_Score"] = (
        100 / (1 + df["Discharge_CV"])
    )

    return df


try:
    df = load_data()
except FileNotFoundError:
    st.error(
        "UAC_Cleaned_Dataset.csv not found. "
        "Keep app.py and the CSV file in the same folder."
    )
    st.stop()

# ---------------------------------------
# 3. SIDEBAR FILTERS
# ---------------------------------------

st.sidebar.header("Dashboard Filters")

start_date = df["Date"].min().date()
end_date = df["Date"].max().date()

selected_dates = st.sidebar.date_input(
    "Select Date Range",
    value=(start_date, end_date),
    min_value=start_date,
    max_value=end_date
)

if len(selected_dates) == 2:
    start_selected, end_selected = selected_dates
else:
    start_selected, end_selected = start_date, end_date

# Ratio toggle
show_ratio_trends = st.sidebar.checkbox(
    "Show KPI Ratio Trends",
    value=True
)

# Threshold settings
st.sidebar.subheader("Threshold Alerts")

transfer_threshold = st.sidebar.number_input(
    "Minimum Transfer Ratio (%)",
    min_value=0.0,
    value=50.0
)

discharge_threshold = st.sidebar.number_input(
    "Minimum Discharge Ratio (%)",
    min_value=0.0,
    value=1.0
)

backlog_threshold = st.sidebar.number_input(
    "Backlog Increase Alert (%)",
    min_value=0.0,
    value=5.0
)

# Filter selected dates
filtered_df = df[
    (df["Date"].dt.date >= start_selected) &
    (df["Date"].dt.date <= end_selected)
].copy()

if filtered_df.empty:
    st.warning("No records available for the selected dates.")
    st.stop()

# ---------------------------------------
# 4. PIPELINE OVERVIEW
# ---------------------------------------
# ---------------------------------------
# # ---------------------------------------
# CARE PIPELINE FLOW VISUALIZATION
# ---------------------------------------

st.header("1. Care Pipeline Flow")

flow1, flow2, flow3 = st.columns(3)

with flow1:
    st.markdown("""
    <div style="
        background-color: #FFFFFF;
        padding: 24px;
        border-radius: 12px;
        border: 1px solid #DCE4EF;
        min-height: 190px;
    ">
        <h3 style="color: #17365D;">1. CBP Custody</h3>
        <p style="color: #475569;">
            Children apprehended and placed in CBP custody.
        </p>
        <p style="color: #64748B; font-size: 14px;">
            Average CBP Custody
        </p>
        <h2 style="color: #17365D;">
            {cbp:,.0f}
        </h2>
    </div>
    """.format(cbp=filtered_df["CBP_Custody"].mean()),
    unsafe_allow_html=True)

with flow2:
    st.markdown("""
    <div style="
        background-color: #FFFFFF;
        padding: 24px;
        border-radius: 12px;
        border: 1px solid #DCE4EF;
        min-height: 190px;
    ">
        <h3 style="color: #17365D;">2. HHS Care</h3>
        <p style="color: #475569;">
            Medical screening, sheltering and case management.
        </p>
        <p style="color: #64748B; font-size: 14px;">
            Average HHS Care
        </p>
        <h2 style="color: #17365D;">
            {hhs:,.0f}
        </h2>
    </div>
    """.format(hhs=filtered_df["HHS_Care"].mean()),
    unsafe_allow_html=True)

with flow3:
    st.markdown("""
    <div style="
        background-color: #FFFFFF;
        padding: 24px;
        border-radius: 12px;
        border: 1px solid #DCE4EF;
        min-height: 190px;
    ">
        <h3 style="color: #17365D;">3. Sponsor Placement</h3>
        <p style="color: #475569;">
            Children discharged from HHS care to vetted sponsors.
        </p>
        <p style="color: #64748B; font-size: 14px;">
            Average Discharges
        </p>
        <h2 style="color: #17365D;">
            {discharges:,.0f}
        </h2>
    </div>
    """.format(discharges=filtered_df["Discharged"].mean()),
    unsafe_allow_html=True)

st.caption(
    "Conceptual pipeline: CBP Custody → HHS Care → Sponsor Placement. "
    "Reported counts are aggregate measures and do not track the same children."
)

# ---------------------------------------
# 5. KPI PANELS
# ---------------------------------------

st.header("3. Efficiency KPI Panels")

kpi1, kpi2, kpi3 = st.columns(3)

kpi1.metric(
    "Transfer Efficiency Ratio",
    f"{filtered_df['Transfer_Efficiency'].mean():.2f}%"
)

kpi2.metric(
    "Discharge Effectiveness",
    f"{filtered_df['Discharge_Effectiveness'].mean():.2f}%"
)

kpi3.metric(
    "Pipeline Throughput",
    f"{filtered_df['Pipeline_Throughput'].mean():.2f}%"
)

kpi4, kpi5 = st.columns(2)

kpi4.metric(
    "Backlog Accumulation Rate",
    f"{filtered_df['Backlog_Accumulation_Rate'].mean():.2f}%"
)

kpi5.metric(
    "Outcome Stability Score",
    f"{filtered_df['Outcome_Stability_Score'].mean():.2f}"
)

# ---------------------------------------
# 6. BOTTLENECK ANALYSIS
# ---------------------------------------

st.header("4. Bottleneck Analysis")

fig_backlog = px.line(
    filtered_df,
    x="Date",
    y=["CBP_Custody", "HHS_Care"],
    title="Children in CBP Custody and HHS Care",
    labels={
        "value": "Number of Children",
        "Date": "Reporting Date",
        "variable": "Pipeline Stage"
    }
)
fig_backlog.update_layout(
    template="plotly_dark",
    paper_bgcolor="#111827",
    plot_bgcolor="#111827",
    font=dict(
        family="Arial",
        color="#E5E7EB",
        size=13
    ),
    title=dict(
        font=dict(size=18, color="#FFFFFF"),
        x=0.02
    ),
    margin=dict(l=30, r=30, t=60, b=40),
    legend_title_text=""
)

fig_backlog.update_xaxes(
    showgrid=False
)

fig_backlog.update_yaxes(
    gridcolor="#374151"
)
st.plotly_chart(fig_backlog, use_container_width=True)

# Backlog accumulation trend
fig_backlog_change = px.bar(
    filtered_df,
    x="Date",
    y="Total_Backlog_Change",
    title="Change in Combined Reported Backlog",
    labels={
        "Total_Backlog_Change": "Change in Children",
        "Date": "Reporting Date"
    }
)

st.plotly_chart(fig_backlog_change, use_container_width=True)

# ---------------------------------------
# 7. OUTCOME TRENDS
# ---------------------------------------
# Monthly Placement Trend
st.subheader("Month-over-Month Placement Trends")

monthly_placement = (
    filtered_df.assign(
        Month=filtered_df["Date"].dt.to_period("M").astype(str)
    )
    .groupby("Month", as_index=False)["Discharged"]
    .mean()
)

fig_monthly_placement = px.line(
    monthly_placement,
    x="Month",
    y="Discharged",
    markers=True,
    title="Monthly Average HHS Discharges",
    labels={
        "Month": "Month",
        "Discharged": "Average Children Discharged"
    }
)

st.plotly_chart(fig_monthly_placement, use_container_width=True)
st.header("5. Outcome Trends")

fig_discharge = px.line(
    filtered_df,
    x="Date",
    y="Discharged",
    title="Children Discharged from HHS Care",
    labels={
        "Discharged": "Children Discharged",
        "Date": "Reporting Date"
    }
)

st.plotly_chart(fig_discharge, use_container_width=True)

# ---------------------------------------
# 8. KPI RATIO TRENDS
# ---------------------------------------

if show_ratio_trends:

    st.header("6. KPI Ratio Trends")

    ratio_columns = [
        "Transfer_Efficiency",
        "Discharge_Effectiveness",
        "Pipeline_Throughput"
    ]

    fig_ratios = px.line(
        filtered_df,
        x="Date",
        y=ratio_columns,
        title="KPI Ratio Trends",
        labels={
            "value": "Ratio (%)",
            "Date": "Reporting Date",
            "variable": "KPI"
        }
    )

    st.plotly_chart(fig_ratios, use_container_width=True)

# ---------------------------------------
# 9. THRESHOLD ALERTS
# ---------------------------------------

st.header("7. Threshold Alerts")

avg_transfer = filtered_df["Transfer_Efficiency"].mean()
avg_discharge = filtered_df["Discharge_Effectiveness"].mean()
max_backlog = filtered_df["Backlog_Accumulation_Rate"].max()

if avg_transfer < transfer_threshold:
    st.warning("Transfer ratio is below the selected threshold.")
else:
    st.success("Transfer ratio meets the selected threshold.")

if avg_discharge < discharge_threshold:
    st.warning("Discharge ratio is below the selected threshold.")
else:
    st.success("Discharge ratio meets the selected threshold.")

if max_backlog > backlog_threshold:
    st.warning("Backlog accumulation exceeded the selected threshold.")
else:
    st.success("No backlog increase exceeded the selected threshold.")

st.caption(
    "Thresholds are user-configured dashboard alerts, "
    "not official performance standards."
)

# ---------------------------------------
# 10. FOOTER
# ---------------------------------------

st.divider()

st.caption(
    "Care Transition Analytics | Unified Mentor Data Science Internship"
)
