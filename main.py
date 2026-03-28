import streamlit as st
import pandas as pd
from charts import heatmap, championship, duel, consistency, tyre, topSpeed


def load_data():
    BASE_URL = "https://raw.githubusercontent.com/SZRoberson/CQ2026_DataTrack/main/data/"
    race = pd.read_csv(BASE_URL + "RaceTimes.csv")
    qual = pd.read_csv(BASE_URL + "QualTimes.csv")
    lap  = pd.read_csv(BASE_URL + "LapTimes.csv")
    return race, qual, lap

race, qual, lap = load_data()
event_map         = race.drop_duplicates("Round").set_index("Round")["Event Name"].to_dict()
team_colors       = race.drop_duplicates("TeamName").set_index("TeamName")["TeamColor"].to_dict()
driver_colors     = race.drop_duplicates("BroadcastName").set_index("BroadcastName")["TeamColor"].apply(lambda x: f"#{x}").to_dict()
broadcast_to_full = race.drop_duplicates("BroadcastName").set_index("BroadcastName")["FullName"].to_dict()



standings = (
    race.sort_values("Round")
    .groupby(["FullName", "TeamName", "Round"])["Points"]
    .sum()
    .reset_index()
)
standings["CumPoints"] = standings.groupby("FullName")["Points"].cumsum()
standings["EventName"] = standings["Round"].map(event_map)



##side bar
st.sidebar.title("📊 Charts")
show_heatmap = st.sidebar.checkbox("🌡️ Season Heatmap",       value=True)
show_line    = st.sidebar.checkbox("🏁 Championship Race",     value=True)
show_duel    = st.sidebar.checkbox("⚔️ Driver Duel",           value=True)
show_scatter = st.sidebar.checkbox("🎯 Pace vs. Consistency",  value=False)
show_tyre    = st.sidebar.checkbox("🔄 Tyre Map",     value=False)
show_speed   = st.sidebar.checkbox("🚀 Top Speed Comparison",  value=False)

##chartss
if show_heatmap: heatmap.render(race)
if show_line:    championship.render(race, standings, driver_colors, broadcast_to_full)
if show_duel:    duel.render(race, qual, lap)
if show_scatter: consistency.render(lap, driver_colors)
if show_tyre:    tyre.render(lap)
if show_speed:   topSpeed.render(lap, driver_colors)