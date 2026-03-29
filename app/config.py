from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    github_token: str = ""
    github_api_base: str = "https://api.github.com"
    github_api_version: str = "2026-03-10"

    @property
    def auth_headers(self) -> dict:
        if not self.github_token:
            raise ValueError(
                "GITHUB_TOKEN is not set. "
                "Add it to your .env file or export it as an environment variable."
            )
        return {
            "Authorization": f"Bearer {self.github_token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": self.github_api_version,
        }


settings = Settings()