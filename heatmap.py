import streamlit as st
import plotly.express as px

def render(race):
    st.subheader("🌡️ Season Heatmap — Every Driver, Every Race")
    pivot = race.pivot_table(
        index="FullName", columns="Event Name", values="Points", aggfunc="sum"
    ).fillna(0)
    pivot = pivot.loc[pivot.sum(axis=1).sort_values(ascending=False).index]
    fig = px.imshow(
        pivot,
        color_continuous_scale=["#1a0000", "#e10600", "#ffd700"],
        labels=dict(color="Points"), aspect="auto",
    )
    fig.update_layout(
        xaxis_tickangle=-45, paper_bgcolor="#0e0e0e",
        plot_bgcolor="#141414", font_color="#f0f0f0", height=600,
    )
    st.plotly_chart(fig, use_container_width=True)