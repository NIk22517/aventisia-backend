import httpx
from fastapi import HTTPException

from app.config import settings

def _get_headers() -> dict:
    try:
        return settings.auth_headers
    except ValueError as exc:
        raise HTTPException(status_code=401, detail=str(exc))
    
def _raise_for_status(response: httpx.Response) -> None:
    """Map GitHub error status codes to FastAPI HTTPExceptions."""
    if response.is_success:
        return

    detail: str
    try:
        payload = response.json()
        detail = payload.get("message", response.text)
    except Exception:
        detail = response.text or f"GitHub API error {response.status_code}"

    status_map = {
        401: 401,
        403: 403,
        404: 404,
        422: 422,
    }
    raise HTTPException(
        status_code=status_map.get(response.status_code, 502),
        detail=detail,
    )
    
async def github_get(path: str, params: dict | None = None) -> list | dict:
    """Perform a GET request to the GitHub API."""
    url = f"{settings.github_api_base}{path}"
    print(url, 'urlrururur')
    async with httpx.AsyncClient(timeout=15) as client:
        response = await client.get(url, headers=_get_headers(), params=params or {})
    _raise_for_status(response)
    print(response, 'response')
    return response.json()