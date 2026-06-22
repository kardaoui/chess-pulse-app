from core.pipeline_api_client import sync_parties


def lancer_synchronisation() -> dict:
    return sync_parties()