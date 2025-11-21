import os

from pydantic_settings import BaseSettings


# load_dotenv()  # w okrągłych nawiasach można podać ścieżkę do .env
# SECRET = os.getenv("secret")

class Settings(BaseSettings):
    secret: str
    host: str = "0.0.0.0"
    port: int = 8000
    model_config = dict(
        env_file=".env"
    )


class DevSettings(Settings):
    model_config = dict(
        env_file=".env.dev"
    )


class ProdSettings(Settings):
    model_config = dict(
        env_file=".env.prod"
    )


match os.getenv("environment"):
    case "dev":
        settings = DevSettings()

    case "prod":
        settings = ProdSettings()

    case _:
        settings = Settings()
