from nicegui import ui
import plotly.graph_objects as go
import pandas as pd
from features.dashboard.service import (
    charger_stats_globales,
    charger_elo_mensuel,
    charger_winrate_ouvertures,
    charger_winrate_moments
)


def create():
    @ui.page("/")
    def dashboard_page():

        # --- En-tête ---
        ui.label("ChessPulse Dashboard").classes("text-3xl font-bold mb-6")

        # --- KPIs globaux ---
        stats = charger_stats_globales()

        with ui.row().classes("w-full gap-4 mb-6"):
            with ui.card().classes("flex-1 text-center"):
                ui.label("Parties jouées").classes("text-gray-500")
                ui.label(str(stats["total_parties"])).classes("text-4xl font-bold")

            with ui.card().classes("flex-1 text-center"):
                ui.label("Victoires").classes("text-gray-500")
                ui.label(str(stats["victoires"])).classes("text-4xl font-bold text-green-600")

            with ui.card().classes("flex-1 text-center"):
                ui.label("Défaites").classes("text-gray-500")
                ui.label(str(stats["defaites"])).classes("text-4xl font-bold text-red-600")

            with ui.card().classes("flex-1 text-center"):
                ui.label("Nulles").classes("text-gray-500")
                ui.label(str(stats["nulles"])).classes("text-4xl font-bold text-gray-600")

        # --- Évolution Elo ---
        elo_data = charger_elo_mensuel()
        df_elo = pd.DataFrame(elo_data)

        fig_elo = go.Figure()
        fig_elo.add_trace(go.Scatter(
            x=df_elo["mois"],
            y=df_elo["elo_moyen"],
            mode="lines+markers",
            name="Elo moyen",
            line=dict(color="#6366f1", width=2),
            marker=dict(size=6)
        ))
        fig_elo.update_layout(
            title="Évolution de l'Elo",
            xaxis_title="Mois",
            yaxis_title="Elo",
            height=350,
            margin=dict(l=40, r=20, t=40, b=40)
        )

        with ui.card().classes("w-full mb-6"):
            ui.plotly(fig_elo).classes("w-full")

        # --- Winrate par moment de la journée ---
        moments_data = charger_winrate_moments()
        df_moments = pd.DataFrame(moments_data)

        fig_moments = go.Figure()
        fig_moments.add_trace(go.Bar(
            x=df_moments["moment_journee"],
            y=df_moments["winrate"],
            marker_color="#6366f1"
        ))
        fig_moments.update_layout(
            title="Winrate par moment de la journée",
            xaxis_title="Moment",
            yaxis_title="Winrate (%)",
            height=350,
            margin=dict(l=40, r=20, t=40, b=40)
        )

        with ui.card().classes("w-full mb-6"):
            ui.plotly(fig_moments).classes("w-full")

        # --- Winrate par ouverture (top 10) ---
        ouvertures_data = charger_winrate_ouvertures()
        df_ouvertures = pd.DataFrame(ouvertures_data).head(10)

        fig_ouvertures = go.Figure()
        fig_ouvertures.add_trace(go.Bar(
            x=df_ouvertures["winrate"],
            y=df_ouvertures["ouverture"],
            orientation="h",
            marker_color="#6366f1"
        ))
        fig_ouvertures.update_layout(
            title="Winrate par ouverture (Top 10)",
            xaxis_title="Winrate (%)",
            yaxis_title="Ouverture",
            height=400,
            margin=dict(l=200, r=20, t=40, b=40)
        )

        with ui.card().classes("w-full mb-6"):
            ui.plotly(fig_ouvertures).classes("w-full")