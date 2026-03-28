import streamlit as st
import plotly.graph_objects as go

def render(race, standings, driver_colors, broadcast_to_full):
    st.subheader("🏁 Championship Race")
    chart_data = race.pivot_table(
        index="Round", columns="BroadcastName", values="Points", aggfunc="sum"
    )
    all_drivers = chart_data.columns.tolist()
    selected_drivers = st.multiselect(
        "Choose Drivers to Compare:", options=all_drivers,
        default=["M VERSTAPPEN", "L NORRIS", "C LECLERC"]
    )
    filtered_data = chart_data[selected_drivers].cumsum()
    fig = go.Figure()
    for driver in selected_drivers:
        y_vals = filtered_data[driver]
        x_vals = filtered_data.index
        fig.add_trace(go.Scatter(
            x=x_vals, y=y_vals, mode="lines", name=driver,
            line=dict(color=driver_colors.get(driver, "#888"), width=2),
            hovertemplate=f"<b>{driver}</b><br>Round %{{x}}<br>%{{y}} pts<extra></extra>",
        ))
        full_name = broadcast_to_full.get(driver)
        d = standings[standings["FullName"] == full_name]
        if not d.empty:
            last = d[d["Round"] == d["Round"].max()].iloc[0]
            fig.add_annotation(
                x=last["Round"], y=last["CumPoints"],
                text="🏎️", showarrow=False, font=dict(size=18), xanchor="left",
            )
    fig.update_layout(hovermode="x unified", xaxis_title="Round", yaxis_title="Cumulative Points")
    st.plotly_chart(fig, use_container_width=True)