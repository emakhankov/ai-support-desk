from typing import Literal

from pydantic import AnyHttpUrl, Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

#Settings наследуется от BaseSettings. Когда позже мы вызовем Settings(), Pydantic выполнит несколько действий:
#прочитает настоящие переменные окружения
#прочитает локальный .env
#применит значения по умолчанию
#преобразует строки к указанным типам
#проверит ограничения
#создаст объект настроек или сообщит об ошибке

class Settings(BaseSettings):
    llm_api_key: SecretStr = Field(
        validation_alias="LLM_API_KEY",
    )
    base_url: AnyHttpUrl = Field(
        default="https://api.proxyapi.ru/v1",
        validation_alias="BASE_URL",
    )
    model: str = Field(
        default="openai/gpt-4.1",
        min_length=1,
        validation_alias="MODEL",
    )
    temperature: float = Field(
        default=0.2,
        ge=0.0,
        le=1.0,
        validation_alias="TEMPERATURE",
    )
    max_output_tokens: int = Field(
        default=80,
        gt=0,
        validation_alias="MAX_OUTPUT_TOKENS",
        )

    chat_input_token_budget: int = Field(
        default=6000,
        gt=0,
        validation_alias="CHAT_INPUT_TOKEN_BUDGET",
    )
    
    request_timeout_seconds: float = Field(
    default=30.0,
    gt=0.0,
    validation_alias="REQUEST_TIMEOUT_SECONDS",
        )
    stream_timeout_seconds: float = Field(
    default=60.0,
    gt=0.0,
    validation_alias="STREAM_TIMEOUT_SECONDS",
    )

    max_retries: int = Field(default=2, ge=0, le=5, validation_alias="MAX_RETRIES")
    
    app_env: Literal["development", "test", "production"] = Field(
        default="development",
        validation_alias="APP_ENV",
        )

    #env_file=".env" указывает локальный файл
    #env_file_encoding="utf-8" задает кодировку
    #env_ignore_empty=True считает пустые значения отсутствующими
    #extra="ignore" разрешает хранить в .env переменные других инструментов, которые не описаны в этом классе
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_ignore_empty=True,
        extra="ignore",
    )

    tool_max_steps: int = Field(
    default=3,
    ge=1,
    le=5,
    validation_alias="TOOL_MAX_STEPS"
    )


