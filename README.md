# Desafio 01 — Busca Semântica com LangChain + Gemini + pgVector

CLI de busca semântica sobre PDF usando LangChain, Gemini e PostgreSQL com pgVector.

## Requisitos

- Python 3.11+
- Docker e Docker Compose
- Google Gemini API Key

## Configuração

```bash
# 1. Criar e ativar ambiente virtual
python3 -m venv venv
source venv/bin/activate

# 2. Instalar dependências
pip install -r requirements.txt

# 3. Configurar variáveis de ambiente
cp .env.example .env
# Edite .env e preencha GOOGLE_API_KEY
```

## Execução

```bash
# 1. Subir o banco de dados
docker compose up -d

# 2. Executar ingestão do PDF
python -m src.ingest

# 3. Rodar o chat
python -m src.chat
```

## Exemplo

```
PERGUNTA: O que é Bitcoin?
RESPOSTA: Bitcoin é um sistema de dinheiro eletrônico ponto-a-ponto...

PERGUNTA: Qual a capital da França?
RESPOSTA: Não tenho informações necessárias para responder sua pergunta.
```

## Testes

```bash
pytest -v
```
