from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.pokemon import Pokemon
from app.schemas.pokemon import PokemonCreate, PokemonUpdate


def criar_pokemon(db: Session, dados: PokemonCreate):
    pokemon = Pokemon(**dados.model_dump())

    db.add(pokemon)
    db.commit()
    db.refresh(pokemon)

    return pokemon


def listar_pokemons(db: Session, skip: int = 0, limit: int = 20):
    statement = select(Pokemon).offset(skip).limit(limit)

    return db.scalars(statement).all()


def buscar_pokemon_por_id(db: Session, pokemon_id: int):
    return db.get(Pokemon, pokemon_id)


def atualizar_pokemon(
    db: Session,
    pokemon: Pokemon,
    dados: PokemonUpdate,
):
    for campo, valor in dados.model_dump().items():
        setattr(pokemon, campo, valor)

    db.commit()
    db.refresh(pokemon)

    return pokemon


def excluir_pokemon(db: Session, pokemon: Pokemon):
    db.delete(pokemon)
    db.commit()
