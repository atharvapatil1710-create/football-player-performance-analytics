import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Football Player Performance Analytics", page_icon="⚽", layout="wide")

@st.cache_data
def load_data():
    return pd.read_csv("football_players.csv")

df = load_data()

st.title("⚽ Football Player Performance Analytics")
st.caption("Explore fictional football player statistics across teams, seasons and positions.")

with st.sidebar:
    st.header("Filters")
    seasons = ["All"] + sorted(df["Season"].unique().tolist())
    teams = ["All"] + sorted(df["Team"].unique().tolist())
    positions = ["All"] + sorted(df["Position"].unique().tolist())
    players = ["All"] + sorted(df["Player"].unique().tolist())
    season = st.selectbox("Season", seasons)
    team = st.selectbox("Team", teams)
    position = st.selectbox("Position", positions)
    player = st.selectbox("Player", players)

filtered = df.copy()
if season != "All": filtered = filtered[filtered["Season"] == season]
if team != "All": filtered = filtered[filtered["Team"] == team]
if position != "All": filtered = filtered[filtered["Position"] == position]
if player != "All": filtered = filtered[filtered["Player"] == player]

if filtered.empty:
    st.warning("No records match these filters.")
    st.stop()

overview, player_tab, team_tab, position_tab = st.tabs(
    ["Overview", "Player Analysis", "Team Analysis", "Position Analysis"]
)

with overview:
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Players", filtered["Player"].nunique())
    c2.metric("Goals", int(filtered["Goals"].sum()))
    c3.metric("Assists", int(filtered["Assists"].sum()))
    c4.metric("Average rating", round(filtered["Rating"].mean(), 2))
    left, right = st.columns(2)
    top_scorers = filtered.groupby("Player", as_index=False)["Goals"].sum().nlargest(10, "Goals")
    left.plotly_chart(px.bar(top_scorers, x="Goals", y="Player", orientation="h",
                             title="Top 10 Goal Scorers", text_auto=True), use_container_width=True)
    top_assists = filtered.groupby("Player", as_index=False)["Assists"].sum().nlargest(10, "Assists")
    right.plotly_chart(px.bar(top_assists, x="Assists", y="Player", orientation="h",
                              title="Top 10 Assist Providers", text_auto=True), use_container_width=True)

with player_tab:
    st.subheader("Player performance")
    player_summary = filtered.groupby(["Player", "Team", "Position"], as_index=False).agg(
        Goals=("Goals", "sum"), Assists=("Assists", "sum"),
        Matches=("Matches", "sum"), Rating=("Rating", "mean"),
        PassAccuracy=("Pass Accuracy", "mean")
    )
    st.dataframe(player_summary.sort_values("Rating", ascending=False), use_container_width=True)
    fig = px.scatter(player_summary, x="Goals", y="Assists", size="Matches", color="Position",
                     hover_name="Player", title="Goals vs Assists")
    st.plotly_chart(fig, use_container_width=True)

with team_tab:
    st.subheader("Team comparison")
    team_summary = filtered.groupby("Team", as_index=False).agg(
        Goals=("Goals", "sum"), Assists=("Assists", "sum"),
        Matches=("Matches", "sum"), Rating=("Rating", "mean")
    ).sort_values("Goals", ascending=False)
    st.dataframe(team_summary, use_container_width=True)
    st.plotly_chart(px.bar(team_summary, x="Team", y=["Goals", "Assists"],
                           barmode="group", title="Team Goals and Assists"),
                    use_container_width=True)

with position_tab:
    st.subheader("Performance by playing position")
    position_summary = filtered.groupby("Position", as_index=False).agg(
        Goals=("Goals", "sum"), Assists=("Assists", "sum"),
        Rating=("Rating", "mean"), Players=("Player", "nunique")
    )
    left, right = st.columns(2)
    left.plotly_chart(px.bar(position_summary, x="Position", y="Goals",
                             title="Goals by Position"), use_container_width=True)
    right.plotly_chart(px.pie(position_summary, names="Position", values="Players",
                              title="Player Distribution by Position"), use_container_width=True)

st.divider()
st.subheader("Filtered dataset")
st.dataframe(filtered, use_container_width=True)
st.download_button("Download filtered CSV", filtered.to_csv(index=False),
                   file_name="filtered_football_players.csv", mime="text/csv")
st.caption("Academic demonstration project. Dataset contains fictional sample records, not official match data.")
