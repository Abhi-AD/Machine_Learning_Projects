import numpy as np
import pandas as pd
import plotly.graph_objects as go

import dash
from dash import html
from dash import dcc
from dash.dependencies import Input, Output

external_scripts = ["https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"]
app = dash.Dash(__name__, external_scripts=external_scripts)
app.layout = html.Div(
    className="min-h-screen bg-gray-100 flex items-center justify-center",
    children=[
        html.Div(
            className="bg-white p-10 rounded-2xl shadow-xl text-center",
            children=[
                html.H1(
                    "My Dash App", className="text-4xl font-bold text-blue-600 mb-4"
                ),
                html.P(
                    "Welcome to my Dash application",
                    className="text-gray-600 text-lg mb-6",
                ),
                html.Button(
                    "Get Started",
                    className="bg-blue-600 text-white px-6 py-3 rounded-lg hover:bg-blue-700",
                ),
            ],
        )
    ],
)


if __name__ == "__main__":
    app.run(debug=True)
