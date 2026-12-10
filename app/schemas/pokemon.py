from pydantic import BaseModel, ConfigDict, Field


class PokemonBase(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    height: int = Field(ge=0)
    weight: int = Field(ge=0)
    types: str = Field(min_length=1, max_length=100)
    sprite: str = Field(min_length=1, max_length=500)


class PokemonCreate(PokemonBase):
    id: int = Field(gt=0)


class PokemonUpdate(PokemonBase):
    pass


class PokemonResponse(PokemonBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
