import streamlit as st
import pandas as pd

def render(race, qual, lap):
    st.subheader("⚔️ Driver Duel")
    all_drivers_full = sorted(race["FullName"].unique())
    col_s1, col_s2 = st.columns(2)
    with col_s1:
        driver1 = st.selectbox("Driver 1", all_drivers_full, index=0)
    with col_s2:
        driver2 = st.selectbox("Driver 2", all_drivers_full, index=1)

    def get_stats(driver):
        r = race[race["FullName"] == driver]
        abbrev = r["Abbreviation"].iloc[0]
        l = lap[lap["Driver"] == abbrev]
        q = qual[qual["FullName"] == driver]
        total_pts     = int(r["Points"].sum())
        wins          = int((r["Position"] == 1).sum())
        podiums       = int((r["Position"] <= 3).sum())
        avg_finish    = round(r["Position"].mean(), 1)
        dnfs          = int((~r["Status"].str.contains("Finished|\+", na=False)).sum())
        best_q3       = pd.to_timedelta(q["Q3"].dropna()).dt.total_seconds().min()
        avg_lap       = pd.to_timedelta(l["LapTime"].dropna()).dt.total_seconds().mean()
        places_gained = round((r["GridPosition"] - r["Position"]).mean(), 1)
        return {
            "total_pts": total_pts, "wins": wins, "podiums": podiums,
            "avg_finish": avg_finish, "dnfs": dnfs,
            "best_q3": round(best_q3, 3) if not pd.isna(best_q3) else "N/A",
            "avg_lap": round(avg_lap, 2) if not pd.isna(avg_lap) else "N/A",
            "places_gained": places_gained,
        }

    s1 = get_stats(driver1)
    s2 = get_stats(driver2)
    st.markdown("---")
    col1, colVS, col2 = st.columns([2, 1, 2])
    with col1:
        st.markdown(f"<h2 style='color:#e10600'>{driver1.split()[-1].upper()}</h2>", unsafe_allow_html=True)
        st.metric("🏆 Points",        s1["total_pts"],     delta=s1["total_pts"] - s2["total_pts"])
        st.metric("🥇 Wins",          s1["wins"],          delta=s1["wins"] - s2["wins"])
        st.metric("🥈 Podiums",       s1["podiums"],       delta=s1["podiums"] - s2["podiums"])
        st.metric("📍 Avg Finish",    s1["avg_finish"],    delta=round(s2["avg_finish"] - s1["avg_finish"], 1))
        st.metric("💀 DNFs",          s1["dnfs"],          delta=s2["dnfs"] - s1["dnfs"])
        st.metric("⚡ Best Q3 (s)",   s1["best_q3"],       delta=round(s2["best_q3"] - s1["best_q3"], 3) if s1["best_q3"] != "N/A" else None)
        st.metric("⏱️ Avg Lap (s)",   s1["avg_lap"],       delta=round(s2["avg_lap"] - s1["avg_lap"], 2) if s1["avg_lap"] != "N/A" else None)
        st.metric("📈 Places Gained", s1["places_gained"], delta=round(s1["places_gained"] - s2["places_gained"], 1))
    with colVS:
        st.markdown("<h1 style='text-align:center; color:#e10600; margin-top:80px'>VS</h1>", unsafe_allow_html=True)
    with col2:
        st.markdown(f"<h2 style='color:#e10600'>{driver2.split()[-1].upper()}</h2>", unsafe_allow_html=True)
        st.metric("🏆 Points",        s2["total_pts"],     delta=s2["total_pts"] - s1["total_pts"])
        st.metric("🥇 Wins",          s2["wins"],          delta=s2["wins"] - s1["wins"])
        st.metric("🥈 Podiums",       s2["podiums"],       delta=s2["podiums"] - s1["podiums"])
        st.metric("📍 Avg Finish",    s2["avg_finish"],    delta=round(s1["avg_finish"] - s2["avg_finish"], 1))
        st.metric("💀 DNFs",          s2["dnfs"],          delta=s1["dnfs"] - s2["dnfs"])
        st.metric("⚡ Best Q3 (s)",   s2["best_q3"],       delta=round(s1["best_q3"] - s2["best_q3"], 3) if s2["best_q3"] != "N/A" else None)
        st.metric("⏱️ Avg Lap (s)",   s2["avg_lap"],       delta=round(s1["avg_lap"] - s2["avg_lap"], 2) if s2["avg_lap"] != "N/A" else None)
        st.metric("📈 Places Gained", s2["places_gained"], delta=round(s2["places_gained"] - s1["places_gained"], 1))