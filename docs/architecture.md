# Arquitetura do Projeto

Este documento detalha a estrutura de pastas e os padrões adotados para o projeto **data-extraction-python**.

## Estrutura de Diretórios

```text
data-extraction-python/
├── .env                  # Variáveis de ambiente locais (não versionadas)
├── .env.example          # Modelo de variáveis de ambiente (versionado)
├── .gitignore            # Arquivos ignorados pelo Git
├── Dockerfile            # Configuração da imagem Docker
├── docker-compose.yml    # Orquestração de serviços (Compose V2)
├── requirements.txt      # Dependências Python
├── README.md             # Documentação principal
├── docs/                 # Documentação técnica do projeto
│   ├── architecture.md   # Este documento
│   └── setup.md          # Guia de instalação e execução
├── src/                  # Código-fonte principal da aplicação
│   ├── __init__.py
│   ├── config.py         # Carregamento centralizado de configurações (.env)
│   ├── extractors/       # Módulos de extração de dados
│   │   ├── __init__.py
│   │   └── sheets_extractor.py
│   └── utils/            # Utilitários gerais (logger, auxiliares)
│       ├── __init__.py
│       └── logger.py
└── data/                 # Diretório de dados local (não versionado)
    ├── raw/              # Dados brutos
    └── processed/        # Dados processados / CSVs exportados
```

## Princípios de Design

1. **Sem Código Hardcoded**: Todos os caminhos de arquivos, IDs de planilhas, credenciais e configurações de banco de dados são lidos estritamente através do módulo `src/config.py` alimentado pelo `.env`.
2. **Separação de Responsabilidades**:
   - `src/config.py`: Gerencia ambientes e valores padrão seguros.
   - `src/utils/logger.py`: Centraliza a formatação e exibição de logs.
   - `src/extractors/`: Contém classes dedicadas para cada fonte de extração.
3. **Persistência Limpa**: As pastas `data/raw` e `data/processed` possuem arquivos `.gitkeep` para preservar a estrutura sem versionar dados reais ou dados sensíveis.
