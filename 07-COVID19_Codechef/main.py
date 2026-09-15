import numpy as np
import pandas as pd
import plotly.graph_objects as go

import dash
from dash import html
from dash import dcc
from dash.dependencies import Input, Output

patients = pd.read_csv("Dataset/IndividualDetails.csv")
total = patients.shape[0]
active = patients[patients["current_status"] == "Hospitalized"].shape[0]
recovered = patients[patients["current_status"] == "Recovered"].shape[0]
deceased = patients[patients["current_status"] == "Deceased"].shape[0]

external_scripts = ["https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"]
app = dash.Dash(__name__, external_scripts=external_scripts)
app.layout = html.Div(
    className="min-h-screen bg-slate-800 py-6 px-4 sm:py-8 sm:px-6 lg:px-8",
    children=[
        # Main Container
        html.Div(
            className="w-full max-w-[1800px] mx-auto",
            children=[
                # Header
                html.H1(
                    "CoronaVirus - India's Perspective",
                    className=(
                        "text-2xl sm:text-3xl md:text-4xl "
                        "font-bold text-white text-center "
                        "mb-6 sm:mb-8 md:mb-10"
                    ),
                ),
                # Statistics Cards
                html.Div(
                    className=(
                        "w-full grid "
                        "grid-cols-1 "
                        "sm:grid-cols-2 "
                        "lg:grid-cols-4 "
                        "gap-4 sm:gap-5 lg:gap-6 "
                        "mb-8 sm:mb-10"
                    ),
                    children=[
                        # Total Cases
                        html.Div(
                            className=(
                                "w-full bg-red-500 "
                                "px-5 py-4 sm:px-6 sm:py-5 "
                                "rounded-lg shadow-md "
                                "hover:shadow-xl transition"
                            ),
                            children=[
                                html.H2(
                                    "Total Cases",
                                    className=(
                                        "text-white "
                                        "text-lg sm:text-xl "
                                        "font-semibold"
                                    ),
                                ),
                                html.P(
                                    total,
                                    className=(
                                        "text-white "
                                        "text-xl sm:text-2xl "
                                        "font-bold mt-2"
                                    ),
                                ),
                            ],
                        ),
                        # Active
                        html.Div(
                            className=(
                                "w-full bg-cyan-500 "
                                "px-5 py-4 sm:px-6 sm:py-5 "
                                "rounded-lg shadow-md "
                                "hover:shadow-xl transition"
                            ),
                            children=[
                                html.H2(
                                    "Active",
                                    className=(
                                        "text-white "
                                        "text-lg sm:text-xl "
                                        "font-semibold"
                                    ),
                                ),
                                html.P(
                                    active,
                                    className=(
                                        "text-white "
                                        "text-xl sm:text-2xl "
                                        "font-bold mt-2"
                                    ),
                                ),
                            ],
                        ),
                        # Recovered
                        html.Div(
                            className=(
                                "w-full bg-yellow-400 "
                                "px-5 py-4 sm:px-6 sm:py-5 "
                                "rounded-lg shadow-md "
                                "hover:shadow-xl transition"
                            ),
                            children=[
                                html.H2(
                                    "Recovered",
                                    className=(
                                        "text-white "
                                        "text-lg sm:text-xl "
                                        "font-semibold"
                                    ),
                                ),
                                html.P(
                                    recovered,
                                    className=(
                                        "text-white "
                                        "text-xl sm:text-2xl "
                                        "font-bold mt-2"
                                    ),
                                ),
                            ],
                        ),
                        # Deaths
                        html.Div(
                            className=(
                                "w-full bg-green-500 "
                                "px-5 py-4 sm:px-6 sm:py-5 "
                                "rounded-lg shadow-md "
                                "hover:shadow-xl transition"
                            ),
                            children=[
                                html.H2(
                                    "Deaths",
                                    className=(
                                        "text-white "
                                        "text-lg sm:text-xl "
                                        "font-semibold"
                                    ),
                                ),
                                html.P(
                                    deceased,
                                    className=(
                                        "text-white "
                                        "text-xl sm:text-2xl "
                                        "font-bold mt-2"
                                    ),
                                ),
                            ],
                        ),
                    ],
                ),
            ],
        )
    ],
)
if __name__ == "__main__":
    app.run(debug=True)
