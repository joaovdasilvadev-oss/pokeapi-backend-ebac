from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.routes.pokemons import router as pokemons_router
from app.core.config import settings
from app.db.database import Base, engine
from app.models.pokemon import Pokemon  # noqa: F401


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="API de gerenciamento de Pokémon integrada à PokéAPI oficial.",
    lifespan=lifespan,
)


app.include_router(pokemons_router)


@app.get("/", tags=["Inicial"])
def inicio():
    return {
        "mensagem": "Bem-vindo à PokéAPI Backend EBAC!",
        "documentacao": "/docs",
    }


@app.get("/health", tags=["Inicial"])
def health_check():
    return {"status": "online"}
