from fastapi import FastAPI, HTTPException

from schemas_and_inputs.email_schemas import EmailInput, EmailResponse
from services.email_service import process_email
from exceptions.exceptions import (
    ConfigurationError,
    TokenBudgetError,
    GuardrailError,
    OutputValidationError,
)
from utils.logger import configure_logging

configure_logging()
app = FastAPI(title="AI Customer Email Assistant")


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/api/v1/emails/process", response_model=EmailResponse)
def process_customer_email(email: EmailInput):
    try:
        return process_email(email)

    except GuardrailError as error:
        raise HTTPException(status_code=422, detail=str(error))

    except TokenBudgetError as error:
        raise HTTPException(status_code=413, detail=str(error))

    except ConfigurationError:
        raise HTTPException(
            status_code=503,
            detail="Model configuration is unavailable.",
        )

    except OutputValidationError:
        raise HTTPException(
            status_code=502,
            detail="The model returned invalid output.",
        )