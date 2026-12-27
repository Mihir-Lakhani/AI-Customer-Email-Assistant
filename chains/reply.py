from langchain_core.runnables import RunnableLambda

from prompts.reply import reply_parser, make_reply_prompt
from guardrails.token_limiter import check_prompt_budget


def build_reply_chain(model):
    parser = reply_parser()
    prompt = make_reply_prompt(parser)

    return prompt | RunnableLambda(check_prompt_budget) | model | parser