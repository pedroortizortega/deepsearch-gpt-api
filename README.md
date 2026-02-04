# deepsearch-gpt-api

API REST en FastAPI para mandar a llamar la función de deep search de OpenAI.

## Requisitos

- Python 3.12
- Variables de entorno:
  - `OPENAI_API_KEY`
  - `OPENAI_MODEL` (opcional, default: `gpt-4o-mini`)
  - `OPENAI_API_URL` (opcional, default: `https://api.openai.com/v1/chat/completions`)

## Instalación

```bash
pip install -r requirements.txt
```

## Ejecución

```bash
uvicorn app.main:app --reload
```

## Endpoint

`POST /deepsearch`

```json
{
  "rfc": "XAXX010101000",
  "company_name": "Empresa Demo"
}
```
