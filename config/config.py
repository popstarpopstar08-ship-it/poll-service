from pydantic_settings import BaseSettings


class Config(BaseSettings):
    MYSQL_USER: str = "user"
    MYSQL_PASSWORD: str = "password"
    MYSQL_HOST: str = "localhost"
    MYSQL_PORT: int = 3308
    MYSQL_DB: str = "poll_db"
    USER_SERVICE_BASE_URL: str = "http://127.0.0.1:8000"

    @property
    def DATABASE_URL(self) -> str:
        return (f"mysql+aiomysql://{self.MYSQL_USER}:{self.MYSQL_PASSWORD}"f"@{self.MYSQL_HOST}:{self.MYSQL_PORT}/{self.MYSQL_DB}")

