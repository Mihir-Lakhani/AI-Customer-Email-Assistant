import os
from asyncio import timeout
from pathlib import Path

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_google_genai import ChatGoogleGenerativeAI


from exceptions.exceptions import ConfigurationError

load_dotenv(Path(__file__).resolve().parent / ".env", override=False)

MODEL = os.getenv("LLM_MODEL") or "gemini-3.5-flash-lite"
CONTEXT_TOKENS = int(os.getenv("MODEL_CONTEXT_TOKENS") or 16000)
OUTPUT_TOKENS = int(os.getenv("MAX_OUTPUT_TOKENS") or 4096)
TOKEN_MARGIN = int(os.getenv("TOKEN_MARGIN") or 256)



def create_model():

    key = os.getenv("GOOGLE_API_KEY")

    if not key:
        raise ConfigurationError

    return ChatGoogleGenerativeAI(
        model= MODEL,
        google_api_key= key,
        max_tokens= CONTEXT_TOKENS,
        timeout= 60,
        max_retries= 0
    )