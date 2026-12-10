import httpx
import respx


def test_rota_inicial(client):
    resposta = client.get("/")

    assert resposta.status_code == 200
    assert "mensagem" in resposta.json()


def test_health_check(client):
    resposta = client.get("/health")

    assert resposta.status_code == 200
    assert resposta.json() == {"status": "online"}


def test_criar_pokemon(client):
    dados = {
        "id": 25,
        "name": "pikachu",
        "height": 4,
        "weight": 60,
        "types": "electric",
        "sprite": "https://exemplo.com/pikachu.png",
    }

    resposta = client.post("/pokemons/", json=dados)

    assert resposta.status_code == 201
    assert resposta.json()["name"] == "pikachu"
    assert resposta.json()["id"] == 25


def test_listar_pokemons(client):
    dados = {
        "id": 25,
        "name": "pikachu",
        "height": 4,
        "weight": 60,
        "types": "electric",
        "sprite": "https://exemplo.com/pikachu.png",
    }

    client.post("/pokemons/", json=dados)

    resposta = client.get("/pokemons/")

    assert resposta.status_code == 200
    assert len(resposta.json()) == 1
    assert resposta.json()[0]["name"] == "pikachu"


def test_buscar_pokemon_por_id(client):
    dados = {
        "id": 25,
        "name": "pikachu",
        "height": 4,
        "weight": 60,
        "types": "electric",
        "sprite": "https://exemplo.com/pikachu.png",
    }

    client.post("/pokemons/", json=dados)

    resposta = client.get("/pokemons/25")

    assert resposta.status_code == 200
    assert resposta.json()["name"] == "pikachu"


def test_buscar_pokemon_inexistente(client):
    resposta = client.get("/pokemons/9999")

    assert resposta.status_code == 404


def test_impedir_pokemon_duplicado(client):
    dados = {
        "id": 25,
        "name": "pikachu",
        "height": 4,
        "weight": 60,
        "types": "electric",
        "sprite": "https://exemplo.com/pikachu.png",
    }

    client.post("/pokemons/", json=dados)
    resposta = client.post("/pokemons/", json=dados)

    assert resposta.status_code == 409


def test_atualizar_pokemon(client):
    dados = {
        "id": 25,
        "name": "pikachu",
        "height": 4,
        "weight": 60,
        "types": "electric",
        "sprite": "https://exemplo.com/pikachu.png",
    }

    client.post("/pokemons/", json=dados)

    dados_atualizados = {
        "name": "raichu",
        "height": 8,
        "weight": 300,
        "types": "electric",
        "sprite": "https://exemplo.com/raichu.png",
    }

    resposta = client.put("/pokemons/25", json=dados_atualizados)

    assert resposta.status_code == 200
    assert resposta.json()["name"] == "raichu"


def test_excluir_pokemon(client):
    dados = {
        "id": 25,
        "name": "pikachu",
        "height": 4,
        "weight": 60,
        "types": "electric",
        "sprite": "https://exemplo.com/pikachu.png",
    }

    client.post("/pokemons/", json=dados)

    resposta = client.delete("/pokemons/25")

    assert resposta.status_code == 204
    assert client.get("/pokemons/25").status_code == 404


def test_atualizar_pokemon_inexistente(client):
    dados = {
        "name": "raichu",
        "height": 8,
        "weight": 300,
        "types": "electric",
        "sprite": "https://exemplo.com/raichu.png",
    }

    resposta = client.put("/pokemons/9999", json=dados)

    assert resposta.status_code == 404


def test_excluir_pokemon_inexistente(client):
    resposta = client.delete("/pokemons/9999")

    assert resposta.status_code == 404


def test_validar_dados_invalidos(client):
    dados = {
        "id": 25,
        "name": "",
        "height": -4,
        "weight": 60,
        "types": "electric",
        "sprite": "https://exemplo.com/pikachu.png",
    }

    resposta = client.post("/pokemons/", json=dados)

    assert resposta.status_code == 422


def test_paginacao(client):
    for pokemon_id in range(1, 4):
        dados = {
            "id": pokemon_id,
            "name": f"pokemon-{pokemon_id}",
            "height": 4,
            "weight": 60,
            "types": "normal",
            "sprite": "https://exemplo.com/pokemon.png",
        }

        client.post("/pokemons/", json=dados)

    resposta = client.get("/pokemons/?skip=1&limit=1")

    assert resposta.status_code == 200
    assert len(resposta.json()) == 1
    assert resposta.json()[0]["id"] == 2


@respx.mock
def test_importar_pokemon_da_pokeapi(client):
    respx.get("https://pokeapi.co/api/v2/pokemon/25").mock(
        return_value=httpx.Response(
            200,
            json={
                "id": 25,
                "name": "pikachu",
                "height": 4,
                "weight": 60,
                "types": [{"type": {"name": "electric"}}],
                "sprites": {"front_default": "https://exemplo.com/pikachu.png"},
            },
        )
    )

    resposta = client.post("/pokemons/import/25")

    assert resposta.status_code == 201
    assert resposta.json()["name"] == "pikachu"
    assert resposta.json()["id"] == 25


@respx.mock
def test_importar_pokemon_inexistente_na_pokeapi(client):
    respx.get("https://pokeapi.co/api/v2/pokemon/9999").mock(
        return_value=httpx.Response(404)
    )

    resposta = client.post("/pokemons/import/9999")

    assert resposta.status_code == 404
    assert resposta.json()["detail"] == "Pokémon não encontrado na PokéAPI."


def test_importar_pokemon_ja_cadastrado(client):
    dados = {
        "id": 25,
        "name": "pikachu",
        "height": 4,
        "weight": 60,
        "types": "electric",
        "sprite": "https://exemplo.com/pikachu.png",
    }

    client.post("/pokemons/", json=dados)

    resposta = client.post("/pokemons/import/25")

    assert resposta.status_code == 409
