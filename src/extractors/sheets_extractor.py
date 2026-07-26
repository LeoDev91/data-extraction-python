"""
Extrator de dados do Google Sheets.
Refatorado para seguir boas práticas de arquitetura de código, orientação a objetos e tratamento de logs/exceções.
"""

from pathlib import Path
import pandas as pd
import gspread
from google.oauth2.service_account import Credentials

from src.config import config
from src.utils.logger import logger

SCOPES = ['https://www.googleapis.com/auth/spreadsheets.readonly']

class SheetsExtractor:
    def __init__(self, credentials_path: str = None, sheet_id: str = None):
        self.credentials_path = credentials_path or config.GOOGLE_CREDENTIALS_FILE
        self.sheet_id = sheet_id or config.GOOGLE_SHEETS_ID

    def connect(self):
        if not Path(self.credentials_path).exists():
            raise FileNotFoundError(f"Arquivo de credenciais não encontrado em: {self.credentials_path}")

        if not self.sheet_id:
            raise ValueError("ID do Google Sheets (GOOGLE_SHEETS_ID) não foi informado.")

        logger.info("Conectando ao Google Sheets...")
        creds = Credentials.from_service_account_file(self.credentials_path, scopes=SCOPES)
        client = gspread.authorize(creds)
        return client.open_by_key(self.sheet_id)

    def extract(self, worksheet_name: str = None) -> pd.DataFrame:
        worksheet_name = worksheet_name or config.WORKSHEET_NAME
        spreadsheet = self.connect()

        logger.info(f"Extraindo aba: {worksheet_name}")
        worksheet = spreadsheet.worksheet(worksheet_name)
        rows = worksheet.get_all_values()

        if not rows:
            logger.warning("A aba selecionada está vazia.")
            return pd.DataFrame()

        raw_headers = rows[0]
        data_rows = rows[1:]

        # Lida com colunas vazias e duplicadas automaticamente (ex: e-mail, e-mail_1, e-mail_2)
        unique_headers = []
        counts = {}

        for idx, col in enumerate(raw_headers):
            name = col.strip() if col and col.strip() else f"coluna_{idx + 1}"
            if name in counts:
                counts[name] += 1
                unique_headers.append(f"{name}_{counts[name]}")
            else:
                counts[name] = 0
                unique_headers.append(name)

        return pd.DataFrame(data_rows, columns=unique_headers)

    @staticmethod
    def clean(df: pd.DataFrame) -> pd.DataFrame:
        if df.empty:
            logger.warning("DataFrame extraído está vazio.")
            return df

        # Normaliza nomes de colunas mantendo sufixos de duplicatas intactos
        df.columns = [str(col).strip().lower().replace(' ', '_') for col in df.columns]
        df.dropna(how='all', inplace=True)
        df.drop_duplicates(inplace=True)
        return df

    def run(self, output_path: Path = None) -> Path:
        output_path = output_path or config.get_output_path()
        df = self.extract()

        logger.info("Limpando dados...")
        df = self.clean(df)

        output_path.parent.mkdir(parents=True, exist_ok=True)
        df.to_csv(output_path, index=False, encoding='utf-8-sig')
        logger.info(f"Dados exportados com sucesso para {output_path} ({len(df)} registros)")
        return output_path

if __name__ == '__main__':
    try:
        extractor = SheetsExtractor()
        extractor.run()
    except Exception as e:
        logger.error(f"Falha ao executar extração: {type(e).__name__} - {e}")
