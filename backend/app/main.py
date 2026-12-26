from fastapi import APIRouter, FastAPI
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Runtime configuration (12-factor: everything comes from the environment)."""

    # BASE_PATH controls the serving prefix; default to the module's path so the
    # pod serves correctly even if the env var does not propagate.
    base_path: str = "/echo-check"


settings = Settings()

app = FastAPI(title="echo-check")

router = APIRouter()


@router.get("/health")
def health() -> dict[str, str]:
    """Kubernetes readiness/liveness probe. Never remove it."""
    return {"status": "ok"}


# Serve every route under the module's public prefix AND at root, so routing is
# robust whether or not the platform ingress strips the prefix.
app.include_router(router, prefix=settings.base_path)
app.include_router(router)
