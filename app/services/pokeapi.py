import httpx

from app.core.config import settings


async def buscar_pokemon(pokemon_id: int) -> dict:
    url = f"{settings.pokeapi_base_url}/pokemon/{pokemon_id}"

    async with httpx.AsyncClient(timeout=10.0) as client:
        response = await client.get(url)
        response.raise_for_status()

    data = response.json()

    return {
        "id": data["id"],
        "name": data["name"],
        "height": data["height"],
        "weight": data["weight"],
        "types": ", ".join(item["type"]["name"] for item in data["types"]),
        "sprite": data["sprites"]["front_default"],
    }
