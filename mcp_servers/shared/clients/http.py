import httpx


def external_client(base_url, timeout=5):
    return httpx.AsyncClient(base_url=base_url, timeout=timeout)
