from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "PokéAPI Backend EBAC"
    app_version: str = "1.0.0"

    database_url: str

    pokeapi_base_url: str = "https://pokeapi.co/api/v2"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )


settings = Settings()
