import requests

def fetch(url: str, timeout: float = 5.0) -> requests.Response:
    """Faz um GET e devolve a resposta. Não analisa nada."""
    return requests.get(url, timeout=timeout)