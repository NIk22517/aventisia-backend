from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import repos

app = FastAPI(
    title="GitHub Cloud Connector",
    description="A connector that integrates with the GitHub API to manage repositories and issues.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(repos.router, prefix="/repos", tags=["Repositories"])


@app.get("/", tags=["Health"])
async def root():
    """Health-check / welcome endpoint."""
    return {
        "service": "GitHub Cloud Connector",
        "version": "1.0.0",
        "status": "running",
        "docs": "/docs",
    }