import httpx
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.pokemon import PokemonCreate, PokemonResponse, PokemonUpdate
from app.services import pokemon_crud
from app.services.pokeapi import buscar_pokemon as consultar_pokeapi

router = APIRouter(prefix="/pokemons", tags=["Pokémons"])


@router.post(
    "/",
    response_model=PokemonResponse,
    status_code=status.HTTP_201_CREATED,
)
def criar_pokemon(dados: PokemonCreate, db: Session = Depends(get_db)):
    existente = pokemon_crud.buscar_pokemon_por_id(db, dados.id)

    if existente:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Pokémon já cadastrado.",
        )

    return pokemon_crud.criar_pokemon(db, dados)


@router.get("/", response_model=list[PokemonResponse])
def listar_pokemons(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    return pokemon_crud.listar_pokemons(db, skip, limit)


@router.get("/{pokemon_id}", response_model=PokemonResponse)
def buscar_pokemon(pokemon_id: int, db: Session = Depends(get_db)):
    pokemon = pokemon_crud.buscar_pokemon_por_id(db, pokemon_id)

    if not pokemon:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pokémon não encontrado.",
        )

    return pokemon


@router.put("/{pokemon_id}", response_model=PokemonResponse)
def atualizar_pokemon(
    pokemon_id: int,
    dados: PokemonUpdate,
    db: Session = Depends(get_db),
):
    pokemon = pokemon_crud.buscar_pokemon_por_id(db, pokemon_id)

    if not pokemon:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pokémon não encontrado.",
        )

    return pokemon_crud.atualizar_pokemon(db, pokemon, dados)


@router.delete("/{pokemon_id}", status_code=status.HTTP_204_NO_CONTENT)
def excluir_pokemon(pokemon_id: int, db: Session = Depends(get_db)):
    pokemon = pokemon_crud.buscar_pokemon_por_id(db, pokemon_id)

    if not pokemon:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pokémon não encontrado.",
        )

    pokemon_crud.excluir_pokemon(db, pokemon)


@router.post(
    "/import/{pokemon_id}",
    response_model=PokemonResponse,
    status_code=status.HTTP_201_CREATED,
)
async def importar_pokemon(pokemon_id: int, db: Session = Depends(get_db)):
    existente = pokemon_crud.buscar_pokemon_por_id(db, pokemon_id)

    if existente:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Pokémon já cadastrado.",
        )

    try:
        dados = await consultar_pokeapi(pokemon_id)

    except httpx.HTTPStatusError as erro:
        if erro.response.status_code == 404:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Pokémon não encontrado na PokéAPI.",
            ) from erro

        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Erro ao consultar a PokéAPI.",
        ) from erro

    except httpx.RequestError as erro:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Não foi possível conectar à PokéAPI.",
        ) from erro

    pokemon = PokemonCreate(**dados)

    return pokemon_crud.criar_pokemon(db, pokemon)
