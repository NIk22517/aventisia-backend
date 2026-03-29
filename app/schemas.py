from typing import Optional
from pydantic import BaseModel, Field


class RepoOwner(BaseModel):
    login: str
    avatar_url: str
    html_url: str


class Repo(BaseModel):
    id: int
    name: str
    full_name: str
    description: Optional[str] = None
    private: bool
    html_url: str
    language: Optional[str] = None
    stargazers_count: int = 0
    forks_count: int = 0
    open_issues_count: int = 0
    updated_at: Optional[str] = None
    owner: RepoOwner



class IssueUser(BaseModel):
    login: str
    html_url: str


class IssueLabel(BaseModel):
    id: int
    name: str
    color: str


class Issue(BaseModel):
    id: int
    number: int
    title: str
    body: Optional[str] = None
    state: str
    html_url: str
    user: Optional[IssueUser] = None
    labels: list[IssueLabel] = []
    created_at: str
    updated_at: str
    closed_at: Optional[str] = None


class CreateIssueRequest(BaseModel):
    owner: str = Field(..., description="Repository owner (user or org)", example="octocat")
    repo: str = Field(..., description="Repository name", example="Hello-World")
    title: str = Field(..., description="Issue title", min_length=1, example="Bug: login fails on Safari")
    body: Optional[str] = Field(None, description="Issue body / description")
    labels: list[str] = Field(default_factory=list, description="Label names to apply")
    assignees: list[str] = Field(default_factory=list, description="GitHub usernames to assign")


class CreateIssueResponse(BaseModel):
    number: int
    title: str
    html_url: str
    state: str
    created_at: str


class CommitAuthor(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    date: Optional[str] = None


class CommitDetail(BaseModel):
    author: Optional[CommitAuthor] = None
    message: str


class Commit(BaseModel):
    sha: str
    commit: CommitDetail
    html_url: str
    author: Optional[IssueUser] = None
