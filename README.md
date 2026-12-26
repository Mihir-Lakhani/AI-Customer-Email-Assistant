# AI Customer Email Assistant

A Python learning project for the BridgeLabz GenAI immersion. The assistant will classify incoming customer emails and draft replies using LangChain, Pydantic and FastAPI.

## Planned workflow

1. Validate the sender, subject and body.
2. Check the token budget for the analysis prompt.
3. Classify the email and extract a summary and key details.
4. Validate the analysis and retry once with corrective feedback if needed.
5. Draft a reply using the original email, validated analysis and hardcoded guidelines.
6. Validate the draft, check its content and return the combined response.

## Project structure

- `main.py` contains the CLI entry point.
- `api.py` will expose the FastAPI routes.
- `config.py` will load model settings and environment variables.
- `schemas.py` will define the Pydantic models.
- `samples.py` will hold hardcoded sample emails.
- `token_limiter.py` will enforce prompt and output budgets.
- `prompts/` will contain reusable chat templates and reply guidelines.
- `chains/` will contain LangChain composition for analysis and reply drafting.
- `services/` will coordinate processing and validation.
- `tests/` is reserved for checks of schemas, budgets, service behaviour and API routes.

## Local setup

Create a Python virtual environment and install the dependencies.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Set `OPENAI_API_KEY` and `LLM_MODEL` in your local .env file. The initial dependency list assumes OpenAI for the model integration. Never commit credentials.

## Development status

The repository currently contains the project scaffold. Implement the schemas, prompts, chains and service before running the CLI or starting the API.

## Scope

The core project drafts replies only. It uses hardcoded samples and guidelines and does not send emails, use a database or require embeddings or a vector store. Celery and customer tool exercises are separate optional experiments.

## Branches

The main branch starts with an empty commit. Development work lives on `develop`, with Git Flow configured locally for feature, release and hotfix branches.
