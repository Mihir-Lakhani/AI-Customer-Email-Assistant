"""
Prompt template
↓
check_prompt_budget()
↓
Budget allowed?
├── No → TokenBudgetError
└── Yes → Gemini
"""

from config import CONTEXT_TOKENS, OUTPUT_TOKENS, TOKEN_MARGIN
from exceptions.exceptions import TokenBudgetError



def check_prompt_budget(prompt):
    messages = prompt.to_messages()

    estimated_tokens = sum(
        len(message.content.encode("utf-8"))
        for message in messages
    )

    total = estimated_tokens + OUTPUT_TOKENS + TOKEN_MARGIN

    if total > CONTEXT_TOKENS:
        raise TokenBudgetError(
            message="The prompt exceeds the configured token budget.",
            token_count=total,
            max_tokens=CONTEXT_TOKENS
        )

    return prompt