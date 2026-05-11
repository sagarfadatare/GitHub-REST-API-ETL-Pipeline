from dotenv import load_dotenv
import os

load_dotenv()


def to_int(value: str, default: int) -> int:
    try:
        return int(value)
    except ValueError:
        return default


class Config:
    BASE_URL: str = "https://api.github.com"

    GITHUB_TOKEN: str = os.environ["GITHUB_TOKEN"]

    GITHUB_ORG: str = os.getenv("GITHUB_ORG", "apache")

    PAGE_SIZE: int = to_int(os.getenv("PAGE_SIZE", "100"), 100)

    MAX_PAGES: int = to_int(os.getenv("MAX_PAGES", "10"), 10)

    REQUEST_TIMEOUT: int = to_int(
        os.getenv("REQUEST_TIMEOUT", "30"),
        30
    )

    DB_URL: str = os.environ["DATABASE_URL"]

    DB_SCHEMA: str = os.getenv("DB_SCHEMA", "raw")

    CHUNK_SIZE: int = to_int(
        os.getenv("CHUNK_SIZE", "500"),
        500
    )


cfg = Config()