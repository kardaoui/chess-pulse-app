from core.pipeline_api_client import (
    get_stats_globales,
    get_elo_mensuel,
    get_winrate_ouvertures,
    get_winrate_moments
)


def charger_stats_globales() -> dict:
    return get_stats_globales()


def charger_elo_mensuel() -> list:
    return get_elo_mensuel()


def charger_winrate_ouvertures() -> list:
    return get_winrate_ouvertures()


def charger_winrate_moments() -> list:
    return get_winrate_moments()