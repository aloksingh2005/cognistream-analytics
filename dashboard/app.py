import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="CogniStream Analytics",
    page_icon="📊",
    layout="wide"
)

# PROFESSIONAL LIGHT THEME
st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #F5F7FB;
}

/* Main headings */
.stApp h1,
.stApp h2,
.stApp h3 {
    color: #17365D !important;
}

/* Description and normal text */
.stApp p,
.stApp label,
.stMarkdown p {
    color: #344054 !important;
}

/* KPI cards */
[data-testid="stMetric"] {
    background-color: #FFFFFF !important;
    border: 1px solid #DCE3ED;
    border-radius: 12px;
    padding: 18px;
}

/* KPI labels */
[data-testid="stMetricLabel"] {
    color: #475467 !important;
}

/* KPI values */
[data-testid="stMetricValue"] {
    color: #17365D !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #EAF0F8;
}

[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] h1 {
    color: #17365D !important;
}

/* Business insight boxes */
[data-testid="stAlert"] p {
    color: #17365D !important;
}

/* Dataframe text */
[data-testid="stDataFrame"] {
    color: #263445 !important;
}

</style>
""", unsafe_allow_html=True)

# LOAD DATA
df = pd.read_csv("data/cleaned_developer_activity.csv")

# HEADER
st.title("📊 CogniStream Analytics")
st.subheader("Developer Productivity & Workflow Insights")

st.write(
    "Explore developer activity, coding hours, interruptions, "
    "commits and workflow patterns."
)

st.divider()

# DEVELOPER FILTER
st.sidebar.title("Dashboard Filters")

developers = ["All Developers"] + sorted(
    df["developer_id"].unique().tolist()
)

selected_developer = st.sidebar.selectbox(
    "Select Developer", developers
)

if selected_developer == "All Developers":
    filtered_df = df.copy()
else:
    filtered_df = df[df["developer_id"] == selected_developer]

# KEY METRICS
st.header("📈 Key Performance Indicators")

total_sessions = len(filtered_df)
total_coding_hours = round(
    filtered_df["duration_minutes"].sum() / 60, 2
)
average_session = round(
    filtered_df["duration_minutes"].mean(), 2
)
total_interruptions = int(filtered_df["interruptions"].sum())

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sessions", total_sessions)
col2.metric("Coding Hours", total_coding_hours)
col3.metric("Avg Session (Minutes)", average_session)
col4.metric("Total Interruptions", total_interruptions)

st.divider()

# DEVELOPER PERFORMANCE
st.header("👨‍💻 Developer-wise Performance")

summary = filtered_df.groupby("developer_id").agg(
    coding_hours=(
        "duration_minutes",
        lambda x: round(x.sum() / 60, 2)
    ),
    interruptions=("interruptions", "sum"),
    commits=("commits", "sum"),
    pull_requests=("pull_requests", "sum")
).reset_index()

st.dataframe(
    summary,
    use_container_width=True,
    hide_index=True
)

st.divider()

# CODING HOURS CHART
st.header("⏱️ Coding Hours by Developer")

fig, ax = plt.subplots(figsize=(10, 4))
ax.bar(summary["developer_id"], summary["coding_hours"])
ax.set_xlabel("Developer")
ax.set_ylabel("Coding Hours")
ax.set_title("Total Coding Hours by Developer")
ax.grid(axis="y", alpha=0.3)

st.pyplot(fig)
plt.close(fig)

# INTERRUPTIONS CHART
st.header("🔔 Interruptions by Developer")

fig, ax = plt.subplots(figsize=(10, 4))
ax.bar(summary["developer_id"], summary["interruptions"])
ax.set_xlabel("Developer")
ax.set_ylabel("Interruptions")
ax.set_title("Total Interruptions by Developer")
ax.grid(axis="y", alpha=0.3)

st.pyplot(fig)
plt.close(fig)

st.divider()

# BUSINESS INSIGHTS
st.header("💡 Key Business Insights")

if not summary.empty:

    top_coder = summary.loc[summary["coding_hours"].idxmax()]
    most_interrupted = summary.loc[summary["interruptions"].idxmax()]

    col1, col2 = st.columns(2)

    col1.info(
        f"Highest recorded coding time: "
        f"{top_coder['developer_id']} "
        f"({top_coder['coding_hours']} hours)"
    )

    col2.warning(
        f"Highest interruptions: "
        f"{most_interrupted['developer_id']} "
        f"({most_interrupted['interruptions']})"
    )

# RAW DATA
with st.expander("📂 View Activity Dataset"):
    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

# FOOTER
st.caption(
    "CogniStream Analytics | Portfolio Project | "
    "Dataset contains synthetic sample data."
)