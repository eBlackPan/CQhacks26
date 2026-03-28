import streamlit as st
import pandas as pd
import plotly.express as px

def render(lap, driver_colors):
    st.subheader("🎯 Driver Pace vs. Consistency")
    st.write("Drivers in the **bottom-right** are fast AND consistent.")
    races = lap[["Round", "Event Name"]].drop_duplicates().sort_values("Round")
    options = {row["Event Name"]: row["Round"] for _, row in races.iterrows()}
    selected = st.selectbox("Select Race:", options=list(options.keys()), key="scatter_race")
    rnd = options[selected]
    d = lap[lap["Round"] == rnd].copy()
    d["LapTime_sec"] = pd.to_timedelta(d["LapTime"]).dt.total_seconds()
    median = d["LapTime_sec"].median()
    valid = d[(d["LapTime_sec"] < median * 1.07) & (d["LapTime_sec"] > median * 0.90)]
    stats = valid.groupby("Driver")["LapTime_sec"].agg(["mean", "std"]).reset_index()
    stats.columns = ["Driver", "AvgLapTime", "LapTimeStd"]
    stats = stats.dropna()
    fig = px.scatter(
        stats, x="AvgLapTime", y="LapTimeStd",
        color="Driver", text="Driver", color_discrete_map=driver_colors,
        labels={"AvgLapTime": "Avg Lap Time (s)", "LapTimeStd": "Std Deviation (s)"}
    )
    fig.update_traces(textposition="top center", marker=dict(size=12), textfont=dict(color="white", size=11))
    fig.add_vline(x=stats["AvgLapTime"].median(), line_width=1, line_dash="dash", line_color="#555")
    fig.add_hline(y=stats["LapTimeStd"].median(), line_width=1, line_dash="dash", line_color="#555")
    fig.update_layout(
        height=600, paper_bgcolor="#0e0e0e", plot_bgcolor="#141414", showlegend=False,
        xaxis=dict(autorange="reversed", title="← Slower | Pace | Faster →", gridcolor="#333"),
        yaxis=dict(title="← Consistent | Consistency | Erratic →", gridcolor="#333")
    )
    st.plotly_chart(fig, use_container_width=True)