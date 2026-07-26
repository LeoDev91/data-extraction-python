# Guia de Instalação e Execução

Este guia orienta como configurar e executar o projeto tanto no ambiente local quanto utilizando **Docker**.

## Pré-requisitos
- Python 3.12+ (para desenvolvimento local)
- Docker e Docker Compose V2

## Configuração do Ambiente

1. **Clonar e acessar o repositório:**
   ```bash
   git clone <URL_DO_REPOSITORIO>
   cd data-extraction-python
   ```

2. **Configurar Variáveis de Ambiente:**
   Copie o modelo `.env.example` para `.env`:
   ```bash
   cp .env.example .env
   ```
   Edite o `.env` informando o `GOOGLE_SHEETS_ID` e o nome do arquivo de credenciais (`credentials.json`), se aplicável.

## Execução via Docker (Recomendado)

O projeto utiliza a especificação moderna do Docker Compose (sem necessidade do campo `version`).

1. **Subir os serviços (Aplicação e Banco PostgreSQL):**
   ```bash
   docker compose up -d
   ```

2. **Executar a extração manualmente:**
   ```bash
   docker compose run --rm app
   ```

3. **Parar os serviços:**
   ```bash
   docker compose down
   ```

## Execução Local (sem Docker)

1. **Criar e ativar o ambiente virtual:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. **Instalar dependências:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Executar o extrator:**
   ```bash
   python -m src.extractors.sheets_extractor
   ```
