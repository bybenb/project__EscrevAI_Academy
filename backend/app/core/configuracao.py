from pydantic_settings import BaseSettings, SettingsConfigDict


class Configuracao(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    DATABASE_URL: str
    SECRET_KEY: str
    ALGORITMO_JWT: str = "HS256"
    MINUTOS_EXPIRACAO_TOKEN: int = 1440
    AMBIENTE: str = "desenvolvimento"
    ORIGENS_CORS: str = "http://localhost:5173"
    TAMANHO_MAXIMO_UPLOAD_MB: int = 20
    DIRETORIO_ARMAZENAMENTO: str = "./armazenamento"
    GROQ_API_KEY: str = ""
    MODELO_IA_PADRAO: str = "llama-3.3-70b-versatile"

    @property
    def origens_cors_lista(self) -> list[str]:
        return [o.strip() for o in self.ORIGENS_CORS.split(",") if o.strip()]


configuracao = Configuracao()