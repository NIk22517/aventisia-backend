from typing import Optional
from fastapi import APIRouter, Query

from app.schemas import Repo, Commit
from app.github_client import github_get

router = APIRouter()

@router.get("", response_model=list[Repo], summary="List authenticated user's repositories")
async def list_repos(
    visibility: Optional[str] = Query(
        None,
        description="Filter by visibility: all | public | private",
        examples="public",
    ),
    sort: str = Query(
        "updated",
        description="Sort by: created | updated | pushed | full_name",
        examples="updated",
    ),
    per_page: int = Query(30, ge=1, le=100, description="Results per page (max 100)"),
    page: int = Query(1, ge=1, description="Page number"),
):
    """
    Returns repositories accessible by the authenticated user (via PAT).
    """
    params: dict = {"sort": sort, "per_page": per_page, "page": page}
    if visibility:
        params["visibility"] = visibility

    data = await github_get("/user/repos", params=params)
    return data


@router.get(
    "/{owner}/{repo}",
    response_model=Repo,
    summary="Get a single repository",
)
async def get_repo(owner: str, repo: str):
    """Fetch metadata for a specific repository by owner and name."""
    data = await github_get(f"/repos/{owner}/{repo}")
    return data

@router.get(
    "/{owner}/{repo}/commits",
    response_model=list[Commit],
    summary="List commits for a repository",
)
async def list_commits(
    owner: str,
    repo: str,
    branch: Optional[str] = Query(None, description="Branch / SHA / tag to list commits from"),
    per_page: int = Query(20, ge=1, le=100),
    page: int = Query(1, ge=1),
):
    """
    Returns a list of commits on a given branch (defaults to the repo's
    default branch if not specified).
    """
    params: dict = {"per_page": per_page, "page": page}
    if branch:
        params["sha"] = branch

    data = await github_get(f"/repos/{owner}/{repo}/commits", params=params)
    return data
