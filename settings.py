from typing import Literal

import dotenv
import pydantic_settings


class Settings(pydantic_settings.BaseSettings):
    context: Literal["local", "preprod"] = "local"

    base_url: str = ""

    timeout: float = 3.0

    # В GIT BASH TERMINAL
    #  source .venv/Scripts/activate
    #  context='preprod' base_url='https://google.com' pytest tests


dotenv.load_dotenv()

settings = Settings(_env_file=dotenv.find_dotenv(f".env.{Settings().context}"))
