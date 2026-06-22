import httpx
from core.config import PIPELINE_API_URL


def _get(endpoint: str) -> dict | list:
    """
    Appel HTTP GET vers la Pipeline API.
    Lève une exception si l'API ne répond pas ou retourne une erreur.
    """
    url = f"{PIPELINE_API_URL}{endpoint}"
    with httpx.Client(timeout=30) as client:
        response = client.get(url)
        response.raise_for_status()
        return response.json()


def _post(endpoint: str) -> dict:
    """
    Appel HTTP POST vers la Pipeline API.
    """
    url = f"{PIPELINE_API_URL}{endpoint}"
    with httpx.Client(timeout=300) as client:
        response = client.post(url)
        response.raise_for_status()
        return response.json()


# --- Stats ---

def get_stats_globales() -> dict:
    return _get("/stats/")

def get_elo_mensuel() -> list:
    return _get("/stats/elo")

def get_winrate_ouvertures() -> list:
    return _get("/stats/ouvertures")

def get_winrate_moments() -> list:
    return _get("/stats/moments")


# --- Games ---

def get_games(limit: int = 50, offset: int = 0,
              format: str = None, couleur: str = None,
              resultat: str = None) -> list:
    params = f"?limit={limit}&offset={offset}"
    if format:
        params += f"&format={format}"
    if couleur:
        params += f"&couleur={couleur}"
    if resultat:
        params += f"&resultat={resultat}"
    return _get(f"/games/{params}")

def get_game_detail(uuid: str) -> dict:
    return _get(f"/games/{uuid}")


# --- Sync ---

def sync_parties() -> dict:
    return _post("/sync/")