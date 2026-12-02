import sqlite3
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st
from scipy import stats

BASE = Path(__file__).resolve().parent
DB = BASE / "bee_tracker_final.db"

st.set_page_config(page_title="Bee-Tracker Data Dashboard", page_icon="🐝", layout="wide", initial_sidebar_state="expanded")

# Clean, light dashboard styling (matching the light dashboard concept)
st.markdown("""
<style>
:root { color-scheme: light; }
.stApp { background: #f7f8fa; color: #20242b; }
[data-testid="stHeader"] { background: rgba(247,248,250,.92); }
[data-testid="stSidebar"] { background: #ffffff; border-right: 1px solid #e7e9ee; }
.block-container { padding-top: 2.1rem; padding-bottom: 3rem; max-width: 1500px; }
h1 { color: #20242b !important; font-weight: 750 !important; letter-spacing: -1.2px; }
h2, h3 { color: #252b34 !important; font-weight: 650 !important; }
p, label, [data-testid="stMarkdownContainer"] { color: #4b5563; }
[data-testid="stMetric"] { background: #ffffff; border: 1px solid #e8ebf0; padding: 18px 20px; border-radius: 14px; box-shadow: 0 2px 8px rgba(25,35,50,.035); }
[data-testid="stMetricLabel"] { color: #667085 !important; }
[data-testid="stMetricValue"] { color: #20242b !important; font-weight: 700; }
[data-testid="stDataFrame"], [data-testid="stTable"] { background: #fff; border-radius: 12px; }
.stSelectbox div[data-baseweb="select"] > div, .stTextInput input { background: #fff; }
.stButton button, .stDownloadButton button { border-radius: 9px; border: 1px solid #e1b84b; background: #f5c84c; color: #252525; font-weight: 650; }
.stButton button:hover, .stDownloadButton button:hover { border-color: #d9a928; background: #f1bd31; color: #202020; }
[data-testid="stAlert"] { border-radius: 12px; }
hr { border-color: #e7e9ee; }
</style>
""", unsafe_allow_html=True)

st.title("🐝 Bee-Tracker")
st.caption("Research data explorer  •  Tracking observations  •  Group metrics")

@st.cache_data
def load_table(query):
    with sqlite3.connect(DB) as conn:
        return pd.read_sql_query(query, conn)

sessions = load_table("SELECT * FROM sessions ORDER BY session_id")
obs = load_table("""
SELECT o.*, s.session_name, s.group_name
FROM observations o JOIN sessions s USING(session_id)
""")
metrics = load_table("""
SELECT m.*, s.session_name, s.group_name
FROM minute_metrics m JOIN sessions s USING(session_id)
""")
tracks = load_table("""
SELECT b.session_id, b.bee_id, s.session_name, s.group_name
FROM bee_tracks b JOIN sessions s USING(session_id)
""")

with st.sidebar:
    st.header("Explore data")
    choices = ["All datasets"] + sessions["session_name"].tolist()
    selected = st.selectbox("Dataset", choices)
    tracked_only = st.checkbox("Tracked bee IDs only", value=True)
    st.divider()
    st.caption("Data sources are kept separate. Group 1 and Group 2 labels are preserved exactly as supplied.")

if selected == "All datasets":
    f_obs, f_metrics, f_sessions = obs.copy(), metrics.copy(), sessions.copy()
else:
    sid = sessions.loc[sessions.session_name == selected, "session_id"].iloc[0]
    f_obs = obs[obs.session_id == sid].copy()
    f_metrics = metrics[metrics.session_id == sid].copy()
    f_sessions = sessions[sessions.session_id == sid].copy()

if tracked_only:
    f_obs = f_obs[f_obs.is_tracked == 1]

total_obs = len(f_obs)
total_bees = f_obs.loc[f_obs.bee_id >= 0, "bee_id"].nunique()
valid_speed = f_obs.speed_mps.dropna()
avg_speed = valid_speed.mean() if len(valid_speed) else float("nan")
n_metrics = len(f_metrics)

c1,c2,c3,c4 = st.columns(4)
c1.metric("Observations", f"{total_obs:,}")
c2.metric("Bee track IDs", f"{total_bees:,}")
c3.metric("Mean recorded speed", f"{avg_speed:.4f} m/s" if pd.notna(avg_speed) else "N/A")
c4.metric("Minute metric rows", f"{n_metrics:,}")

st.subheader("Dataset inventory")
inventory = sessions[["session_id","session_name","group_name","source_file","start_time","end_time"]].copy()
inventory["observations"] = inventory.session_id.map(obs.groupby("session_id").size()).fillna(0).astype(int)
inventory["tracked observations"] = inventory.session_id.map(obs[obs.is_tracked == 1].groupby("session_id").size()).fillna(0).astype(int)
inventory["bee track IDs"] = inventory.session_id.map(tracks.groupby("session_id").size()).fillna(0).astype(int)
st.dataframe(inventory.drop(columns=["session_id"]), use_container_width=True, hide_index=True)

st.subheader("Bee movement")
if not f_obs.empty:
    movement = f_obs.copy()
    movement["timestamp"] = pd.to_datetime(movement.timestamp, errors="coerce", utc=True)
    movement = movement.dropna(subset=["timestamp","speed_mps"])
    if not movement.empty:
        movement["time_bin"] = movement.timestamp.dt.floor("1min")
        trend = movement.groupby(["session_name","time_bin"], as_index=False).speed_mps.mean()
        fig = px.line(trend, x="time_bin", y="speed_mps", color="session_name",
                      labels={"time_bin":"Time","speed_mps":"Mean speed (m/s)","session_name":"Dataset"},
                      title="Average recorded bee speed over time", template="plotly_white")
        st.plotly_chart(fig, use_container_width=True)
        st.caption("This chart summarizes recorded track observations. Track IDs can reset and do not prove persistent individual bee identity.")
    else:
        st.info("No valid speed observations in this selection.")
else:
    st.info("No observations match the selected filters.")

st.subheader("Minute-level metrics")
if not f_metrics.empty:
    metric_choice = st.selectbox("Metric", ["avg_speed_mps","mean_huddling_pct"],
                                 format_func=lambda x: "Average speed (m/s)" if x=="avg_speed_mps" else "Mean huddling (%)")
    plotdata = f_metrics.dropna(subset=[metric_choice])
    if not plotdata.empty:
        fig2 = px.line(plotdata, x="minute", y=metric_choice, color="group_name",
                       markers=True,
                       labels={"minute":"Minute index","avg_speed_mps":"Average speed (m/s)",
                               "mean_huddling_pct":"Mean huddling (%)","group_name":"Group"},
                       title="Supplied minute-level group metrics", template="plotly_white")
        st.plotly_chart(fig2, use_container_width=True)
    else:
        st.info("The selected metric has no non-missing values.")
else:
    st.info("No minute-level metrics are available for this dataset. The repository database contains frame-level observations but no populated minute summary rows.")

st.subheader("Exploratory paired comparison")
st.write("This comparison is calculated from the supplied Group 1 and Group 2 minute-metrics CSV files, matching rows by minute index and retaining only complete pairs.")
g1 = metrics[metrics.session_id=="paired_group_1"][["minute","avg_speed_mps","mean_huddling_pct"]]
g2 = metrics[metrics.session_id=="paired_group_2"][["minute","avg_speed_mps","mean_huddling_pct"]]
comparison_rows = []
for col, label in [("avg_speed_mps","Average speed (m/s)"),("mean_huddling_pct","Mean huddling (%)")]:
    paired = g1[["minute",col]].merge(g2[["minute",col]],on="minute",suffixes=("_g1","_g2")).dropna()
    if len(paired) >= 2:
        result = stats.ttest_rel(paired[f"{col}_g1"], paired[f"{col}_g2"])
        comparison_rows.append({
            "Metric":label,
            "Complete paired minutes":len(paired),
            "Group 1 mean":paired[f"{col}_g1"].mean(),
            "Group 2 mean":paired[f"{col}_g2"].mean(),
            "Mean difference (G1 - G2)":(paired[f"{col}_g1"]-paired[f"{col}_g2"]).mean(),
            "Paired t-test p-value":result.pvalue
        })
if comparison_rows:
    st.dataframe(pd.DataFrame(comparison_rows).round(6), use_container_width=True, hide_index=True)
    st.warning("Interpret cautiously: the supplied files do not identify treatment/control conditions, and minute-index matching does not establish independent biological replicates. These are exploratory dataset comparisons, not evidence that a treatment caused a change.")
else:
    st.info("Not enough paired metric rows to calculate a comparison.")

st.subheader("Raw observation records")
st.caption("Showing up to 500 rows from the current dataset/filter.")
show_cols = ["session_name","timestamp","frame","bee_id","x","y","speed_mps","idle","is_tracked","source_file"]
available = [c for c in show_cols if c in f_obs.columns]
st.dataframe(f_obs[available].head(500), use_container_width=True, hide_index=True)
st.download_button("Download filtered observations (CSV)", f_obs[available].to_csv(index=False).encode("utf-8"),
                   file_name="bee_tracker_observations.csv", mime="text/csv")

st.subheader("Data coverage and limitations")
st.markdown("""
- **Environmental sensor data:** the supplied SQLite databases contain an `environment_summary_per_minute` table, but it has zero rows. No BME280 temperature/humidity readings were included in these uploads.
- **Huddling:** minute-level huddling values exist in the supplied metrics CSVs; the database's `mean_huddling` field is empty in the source group databases.
- **Track identity:** a tracker ID represents a track during a run. It may change after tracking loss or restart; it should not be described as a permanent biological identity.
- **Group meaning:** files say Group 1 and Group 2, but do not specify which is control, treatment, engineered bacteria, or pesticide-exposed.
- **Repository database:** this is a separate local run from September 29, 2026, and should not be merged analytically with the November paired test runs without confirming experimental metadata.
""")
st.caption("Built from the Bee-Tracker repository database and the supplied Paired T-Test 1 data package.")
