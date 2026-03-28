import streamlit as st
import plotly.graph_objects as go

def render(lap):
    st.subheader("🔄 Tyre Strategy Map")
    compound_colors = {
        "SOFT": "#e10600", "MEDIUM": "#ffd700",
        "HARD": "#f0f0f0", "INTERMEDIATE": "#39b54a", "WET": "#0067ff",
    }
    races = lap[["Round", "Event Name"]].drop_duplicates().sort_values("Round")
    options = {row["Event Name"]: row["Round"] for _, row in races.iterrows()}
    selected = st.selectbox("Select Race", options=list(options.keys()), key="tyre_race")
    rnd = options[selected]
    race_laps = lap[lap["Round"] == rnd].copy()
    drivers = sorted(race_laps["Driver"].unique())
    fig = go.Figure()
    seen = set()
    for driver in drivers:
        d = race_laps[race_laps["Driver"] == driver].sort_values("LapNumber")
        for stint_num in d["Stint"].unique():
            stint = d[d["Stint"] == stint_num]
            compound = stint["Compound"].iloc[0]
            color = compound_colors.get(compound, "#888")
            start_lap = stint["LapNumber"].min()
            end_lap = stint["LapNumber"].max()
            show = compound not in seen
            seen.add(compound)
            fig.add_trace(go.Bar(
                x=[end_lap - start_lap + 1], y=[driver],
                base=start_lap - 1, orientation="h",
                marker_color=color, marker_line=dict(color="#0e0e0e", width=1),
                name=compound, legendgroup=compound, showlegend=show,
                hovertemplate=(
                    f"<b>{driver}</b><br>Compound: {compound}<br>"
                    f"Laps: {int(start_lap)}–{int(end_lap)}<br>"
                    f"Stint length: {int(end_lap - start_lap + 1)} laps<extra></extra>"
                ),
            ))
    fig.update_layout(
        barmode="overlay", xaxis_title="Lap Number", yaxis_title="Driver",
        xaxis=dict(gridcolor="#222"), yaxis=dict(gridcolor="#222"),
        legend_title="Compound", height=600,
        paper_bgcolor="#0e0e0e", plot_bgcolor="#141414", font_color="#f0f0f0",
    )
    st.plotly_chart(fig, use_container_width=True)