# extract_sheets.py
# Extrai dados de uma planilha Google Sheets e exporta como CSV

import pandas as pd
import gspread
from google.oauth2.service_account import Credentials
import os
from dotenv import load_dotenv

load_dotenv()

SCOPES = ['https://www.googleapis.com/auth/spreadsheets.readonly']

def connect_sheets(credentials_file: str, sheet_id: str):
    creds = Credentials.from_service_account_file(credentials_file, scopes=SCOPES)
    client = gspread.authorize(creds)
    return client.open_by_key(sheet_id)

def extract_to_dataframe(spreadsheet, worksheet_name: str) -> pd.DataFrame:
    worksheet = spreadsheet.worksheet(worksheet_name)
    data = worksheet.get_all_records()
    return pd.DataFrame(data)

def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    df.columns = [col.strip().lower().replace(' ', '_') for col in df.columns]
    df.dropna(how='all', inplace=True)
    df.drop_duplicates(inplace=True)
    return df

if __name__ == '__main__':
    credentials_file = os.getenv('GOOGLE_CREDENTIALS_FILE', 'credentials.json')
    sheet_id = os.getenv('GOOGLE_SHEETS_ID')
    worksheet_name = os.getenv('WORKSHEET_NAME', 'Sheet1')
    output_file = 'sample-data/output.csv'

    print('Conectando ao Google Sheets...')
    spreadsheet = connect_sheets(credentials_file, sheet_id)

    print(f'Extraindo aba: {worksheet_name}')
    df = extract_to_dataframe(spreadsheet, worksheet_name)

    print('Limpando dados...')
    df = clean_dataframe(df)

    df.to_csv(output_file, index=False, encoding='utf-8-sig')
    print(f'Dados exportados para {output_file} ({len(df)} registros)')
