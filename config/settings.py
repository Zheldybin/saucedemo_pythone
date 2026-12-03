import os
from dotenv import load_dotenv

# Загружаем переменные из .env
load_dotenv()

# Читаем значения
def get_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Не задана переменная: {name}")
    return value

SAUCE_USERNAME = get_env("SAUCE_USERNAME")
SAUCE_PASSWORD = get_env("SAUCE_PASSWORD")