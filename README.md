# PokéAPI Backend EBAC

API REST desenvolvida com Python e FastAPI para gerenciamento de Pokémon, integrada à PokéAPI oficial e utilizando PostgreSQL como banco de dados relacional.

O projeto foi desenvolvido como atividade final do curso Back-End Python da EBAC.

## 🚀 API publicada

A aplicação está hospedada na plataforma Render e utiliza PostgreSQL na nuvem através do Neon.

- **API online:** https://pokeapi-backend-ebac.onrender.com
- **Documentação Swagger:** https://pokeapi-backend-ebac.onrender.com/docs
- **Verificação de saúde:** https://pokeapi-backend-ebac.onrender.com/health

## Tecnologias utilizadas

- Python 3.14
- FastAPI
- SQLAlchemy
- PostgreSQL
- Pydantic
- HTTPX
- Docker e Docker Compose
- Pytest
- Ruff
- GitHub Actions
- Poetry
- Render
- Neon

## Funcionalidades

- Integração com a PokéAPI oficial.
- Importação de Pokémon da API externa.
- Armazenamento dos dados no PostgreSQL.
- Cadastro de Pokémon.
- Listagem com paginação.
- Busca por ID.
- Atualização de registros.
- Exclusão de registros.
- Validação de dados.
- Tratamento de erros HTTP.
- Documentação automática com Swagger.
- Testes automatizados.
- Integração contínua com GitHub Actions.

## Estrutura do projeto

```text
pokeapi-backend-ebac/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── app/
│   ├── api/
│   │   └── routes/
│   │       └── pokemons.py
│   ├── core/
│   │   └── config.py
│   ├── db/
│   │   └── database.py
│   ├── models/
│   │   └── pokemon.py
│   ├── schemas/
│   │   └── pokemon.py
│   ├── services/
│   │   ├── pokeapi.py
│   │   └── pokemon_crud.py
│   └── main.py
│
├── tests/
│   ├── conftest.py
│   └── test_pokemons.py
│
├── .dockerignore
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
└── README.md
```

## Como executar o projeto

### Pré-requisitos

- Docker Desktop instalado e em execução.
- Git.

### 1. Clonar o repositório

```bash
git clone https://github.com/joaovdasilvadev-oss/pokeapi-backend-ebac.git
```

### 2. Entrar na pasta

```bash
cd pokeapi-backend-ebac
```

### 3. Configurar as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto, utilizando o `.env.example` como referência.

Configure as credenciais do PostgreSQL e a URL de conexão com o banco de dados.

### 4. Executar com Docker Compose

```bash
docker compose up -d --build
```

O Docker Compose inicia a aplicação FastAPI e o banco de dados PostgreSQL.

### 5. Acessar a API localmente

Aplicação:

http://localhost:8000

Documentação Swagger:

http://localhost:8000/docs

Documentação OpenAPI:

http://localhost:8000/openapi.json

Verificação de saúde:

http://localhost:8000/health

## Endpoints disponíveis

| Método | Endpoint | Descrição |
|---|---|---|
| GET | `/` | Página inicial da API |
| GET | `/health` | Verificação de disponibilidade |
| POST | `/pokemons/` | Cadastra um Pokémon |
| GET | `/pokemons/` | Lista Pokémon com paginação |
| GET | `/pokemons/{pokemon_id}` | Busca Pokémon por ID |
| PUT | `/pokemons/{pokemon_id}` | Atualiza um Pokémon |
| DELETE | `/pokemons/{pokemon_id}` | Exclui um Pokémon |
| POST | `/pokemons/import/{pokemon_id}` | Importa Pokémon da PokéAPI oficial |

### Exemplo de importação

Requisição:

```http
POST /pokemons/import/25
```

Importa o Pokémon de ID 25 (Pikachu) da PokéAPI oficial e armazena seus dados no banco de dados.

### Exemplo de paginação

```http
GET /pokemons/?skip=0&limit=20
```

Os parâmetros permitem controlar o deslocamento e a quantidade de registros retornados.

## Testes automatizados

Os testes são executados com Pytest e utilizam SQLite em memória para isolar os dados de teste.

Para executar:

```bash
poetry run pytest -v
```

Para executar com relatório de cobertura:

```bash
poetry run pytest --cov=app --cov-report=term-missing
```

A suíte atual possui 16 testes automatizados e apresentou 94% de cobertura de código.

## Qualidade do código

O Ruff é utilizado para verificar a qualidade e a formatação do código.

Verificar:

```bash
poetry run ruff check .
```

Conferir formatação:

```bash
poetry run ruff format --check .
```

Formatar:

```bash
poetry run ruff format .
```

## Integração contínua

O projeto utiliza GitHub Actions para executar automaticamente:

- Verificação de qualidade com Ruff.
- Verificação de formatação.
- Testes automatizados com Pytest.
- Relatório de cobertura.

O workflow é acionado em pushes e pull requests direcionados à branch `main`.

## Deploy

A aplicação está publicada no Render, com banco de dados PostgreSQL hospedado no Neon.

O deploy está associado ao repositório GitHub.

**Links:**

- API: https://pokeapi-backend-ebac.onrender.com
- Swagger: https://pokeapi-backend-ebac.onrender.com/docs
- Health Check: https://pokeapi-backend-ebac.onrender.com/health

## API externa

PokéAPI oficial:

https://pokeapi.co/

## Autor

Desenvolvido como projeto de conclusão do curso Back-End Python da EBAC.

GitHub: https://github.com/joaovdasilvadev-oss