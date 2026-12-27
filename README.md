# AI Customer Email Assistant

A Python learning project for the BridgeLabz GenAI immersion. The assistant will classify incoming customer emails and draft replies using LangChain, Pydantic and FastAPI.

## Workflow

1. Validate the sender, subject and body.
2. Check the token budget for the analysis prompt.
3. Classify the email and extract a summary and key details.
4. Validate the analysis and retry once with corrective feedback if needed.
5. Draft a reply using the original email, validated analysis and hardcoded guidelines.
6. Validate the draft, check its content and return the combined response.

## Project structure

- `main.py` contains the CLI entry point.
- `api.py` exposes the FastAPI routes.
- `config.py` loads model settings and environment variables.
- `schemas.py` defines the Pydantic models.
- `sample_inputs.py` holds hardcoded sample emails.
- `token_limiter.py` checks prompt budgets.
- `prompts/` contains reusable chat templates and reply guidelines.
- `chains/` contains LangChain composition for analysis and reply drafting.
- `services/` coordinates processing and validation.
- `tests/` is reserved for checks of schemas, budgets, service behaviour and API routes.

## Local setup

The local environment was created with Python 3.14 on Windows. The requirements file pins the installed packages, including their dependencies. Use Python 3.14 to reproduce this environment.

Create a Python virtual environment and install the dependencies if you have not already done so.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Set `OPENAI_API_KEY` and `LLM_MODEL` in your local .env file. If the file does not exist, copy `.env.example` to `.env` first. Never commit credentials. An empty model name defaults to `gpt-4o-mini`.

If .env already exists, edit it directly instead of copying the example over it. In IntelliJ, select `.venv\Scripts\python.exe` as the project interpreter.

## Run the CLI

```powershell
python main.py
```

Choose a sample, enter a custom email, or quit. Processing makes model API calls and may incur provider charges.

## Run the API

```powershell
python -m uvicorn api:app --reload
```

Open http://127.0.0.1:8000/docs to submit a request. The API provides `GET /health` and `POST /api/v1/emails/process`.

```json
{
  "sender_name": "Anita",
  "subject": "Charged twice for my order",
  "body": "I was charged twice for order 4821. Please fix this today."
}
```

## Validation and token limits

Each stage validates its output with Pydantic and retries once when parsing or validation fails. A second failure returns a processing error. Model provider errors are reported separately.

Optional environment settings are `MODEL_CONTEXT_TOKENS` (default 16000), `MAX_OUTPUT_TOKENS` (default 700) and `TOKEN_MARGIN` (default 256). Set the context budget to suit the selected model. Token counts include an estimate of message overhead and can differ from provider accounting. The limiter rejects oversized prompts before a model call.

## Guardrails

The prompts separate system instructions from email data. The validation service also rejects a few common instructions that try to override the task. It replaces drafts containing certain explicit promises with a message requesting human review. High urgency, billing and refund cases are marked for review.

These phrase checks cover only the listed patterns. They cannot guarantee factual accuracy or detect every prompt injection. Review drafts before using them.

## Scope

The core project drafts replies only. It uses hardcoded samples and guidelines and does not send emails, use a database or require embeddings or a vector store. Celery and customer tool exercises are separate optional experiments.

## Branches

The main branch starts with an empty commit. Development work lives on `develop`, with Git Flow configured locally for feature, release and hotfix branches.
