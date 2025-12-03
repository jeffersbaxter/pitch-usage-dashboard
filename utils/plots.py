import plotly.express as px
import pandas as pd


def velocity_trend(df):
    temp = (
        df.groupby(["game_date", "pitch_type"])["release_speed"]
        .mean()
        .reset_index()
    )
    fig = px.line(
        temp,
        x="game_date",
        y="release_speed",
        color="pitch_type",
        title="Velocity Trend by Pitch Type",
        markers=True
    )
    fig.update_layout(hovermode="x unified")
    return fig


def pitch_mix(df):
    temp = (
        df.groupby(["pitch_type", df["game_date"].dt.to_period("M")])
        .size()
        .reset_index(name="count")
    )
    temp["game_date"] = temp["game_date"].astype(str)
    fig = px.bar(
        temp,
        x="game_date",
        y="count",
        color="pitch_type",
        title="Monthly Pitch Mix",
    )
    return fig


def release_points(df):
    fig = px.scatter(
        df,
        x="release_pos_x",
        y="release_pos_z",
        hover_data=["events"],
        color="pitch_type",
        title="Release Point Scatter",
        opacity=0.6,
    )
    fig.update_yaxes(title="Release Height (ft)")
    fig.update_xaxes(title="Release Side (ft)")
    return fig
