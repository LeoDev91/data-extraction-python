"""
Módulo de Configuração Centralizada.
Carrega variáveis de ambiente e evita valores hardcoded no código.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Carrega .env da raiz do projeto
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

class Config:
    # Google Sheets
    GOOGLE_CREDENTIALS_FILE: str = os.getenv("GOOGLE_CREDENTIALS_FILE", "credentials.json")
    GOOGLE_SHEETS_ID: str = os.getenv("GOOGLE_SHEETS_ID", "")
    WORKSHEET_NAME: str = os.getenv("WORKSHEET_NAME", "Sheet1")

    # Diretórios
    DATA_OUTPUT_DIR: Path = BASE_DIR / os.getenv("DATA_OUTPUT_DIR", "data/processed")
    OUTPUT_FILE_NAME: str = os.getenv("OUTPUT_FILE_NAME", "output.csv")

    # Database
    DB_HOST: str = os.getenv("DB_HOST", "localhost")
    DB_PORT: int = int(os.getenv("DB_PORT", "5432"))
    DB_NAME: str = os.getenv("DB_NAME", "")
    DB_USER: str = os.getenv("DB_USER", "")
    DB_PASS: str = os.getenv("DB_PASS", "")

    @classmethod
    def get_output_path(cls) -> Path:
        cls.DATA_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        return cls.DATA_OUTPUT_DIR / cls.OUTPUT_FILE_NAME

config = Config()
