import streamlit as st
import plotly.express as px

def render(lap, driver_colors):
    st.subheader("🚀 Top Speed Comparison (Speed Trap)")
    races = lap[["Round", "Event Name"]].drop_duplicates().sort_values("Round")
    options = {row["Event Name"]: row["Round"] for _, row in races.iterrows()}
    selected = st.selectbox("Select Race:", options=list(options.keys()), key="speed_race")
    rnd = options[selected]
    race_laps = lap[lap["Round"] == rnd].copy()
    top_speeds = (
        race_laps.dropna(subset=["SpeedST"])
        .groupby("Driver")["SpeedST"].max()
        .reset_index()
        .sort_values("SpeedST", ascending=True)
    )
    fig = px.bar(
        top_speeds, x="SpeedST", y="Driver", orientation="h",
        color="Driver", color_discrete_map=driver_colors,
        text=top_speeds["SpeedST"].round(1),
        labels={"SpeedST": "Top Speed (km/h)", "Driver": ""}
    )
    fig.update_traces(textposition="outside", textfont=dict(color="white"))
    fig.update_layout(
        height=650, paper_bgcolor="#0e0e0e", plot_bgcolor="#141414", showlegend=False,
        xaxis=dict(
            title="Top Speed (km/h)", gridcolor="#333",
            range=[top_speeds["SpeedST"].min() - 20, top_speeds["SpeedST"].max() + 5]
        ),
        yaxis=dict(gridcolor="#333")
    )
    st.plotly_chart(fig, use_container_width=True)