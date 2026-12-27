import json
from functools import lru_cache

from config import create_model
from chains.analysis import build_analysis_chain
from chains.reply import build_reply_chain
from schemas_and_inputs.email_schemas import EmailResponse
from guardrails.input_guardrails import check_email
from guardrails.output_guardrails import check_draft
from services.validation_service import run_with_retry
from utils.logger import get_logger

logger = get_logger(__name__)


@lru_cache
def get_chains():
    logger.info("Getting chains")
    model = create_model()

    return (
        build_analysis_chain(model),
        build_reply_chain(model),
    )


def process_email(email):

    logger.info("Email processing started")

    check_email(email)

    analysis_chain, reply_chain = get_chains()

    analysis = run_with_retry(
        analysis_chain,
        {"email": email.model_dump_json()},
        "Analysis",
    )

    data = {
        "email": email.model_dump(),
        "analysis": analysis.model_dump(),
    }

    reply = run_with_retry(
        reply_chain,
        {"data": json.dumps(data)},
        "Reply",
    )

    reply = check_draft(analysis, reply)

    logger.info("Reply generation completed")

    return EmailResponse(
        analysis=analysis,
        reply=reply,
    )