import dash
from dash import html, dcc, Input, Output
# import pandas as pd

from utils.data_loader import load_pitcher_data
from utils.plots import velocity_trend, pitch_mix, release_points
from pybaseball import playerid_lookup

# ------------------------------
# Create App
# ------------------------------
app = dash.Dash(__name__)


pitchers = [
    "Gilbert, Logan", 
    "Kirby, George",
    "Woo, Bryan",
    "Hancock, Emerson"
]

# ------------------------------
# Layout
# ------------------------------
app.layout = html.Div([
    html.H1("Pitcher Usage & Trend Dashboard", style={'textAlign': 'center'}),

    html.Div([
        html.Label("Search by Pitcher"),
        dcc.Dropdown(pitchers, "Gilbert, Logan", id="player-dropdown")
    ], style={'width': '40%', 'margin': 'auto'}),

    html.Br(),
    html.Div(id="output-name", style={'textAlign': 'center', 'fontStyle': 'italic'}),

    dcc.Tabs(id="tabs", value="vel", children=[
        dcc.Tab(label="Velocity", value="vel"),
        dcc.Tab(label="Pitch Mix", value="mix"),
        dcc.Tab(label="Release Points", value="rel"),
    ]),

    dcc.Loading(
        html.Div(id="tab-content", style={'padding': '20px'}),
        id="loading-component"
    ),
])


# ------------------------------
# Callbacks
# ------------------------------
@app.callback(
    Output("tab-content", "children"),
    Output("output-name", "children"),
    Input("player-dropdown", "value"),
    Input("tabs", "value"),
)
def update_dashboard(name, tab):
    try:
        last, first = [x.strip() for x in name.split(",")]
        pid = playerid_lookup(last, first).iloc[0]["key_mlbam"]
    except:
        return html.Div("Invalid name format."), ""

    df = load_pitcher_data(pid)

    if df.empty:
        return html.Div("No data found."), name

    if tab == "vel":
        return dcc.Graph(figure=velocity_trend(df)), name
    if tab == "mix":
        return dcc.Graph(figure=pitch_mix(df)), name
    if tab == "rel":
        return dcc.Graph(figure=release_points(df)), name

    return html.Div("Error."), name


# ------------------------------
# Run
# ------------------------------
if __name__ == "__main__":
    app.run(debug=True)
