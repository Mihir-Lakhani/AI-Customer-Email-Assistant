from langchain_core.runnables import RunnableLambda

from prompts.analysis import analysis_parser, make_analysis_prompt
from guardrails.token_limiter import check_prompt_budget


def build_analysis_chain(model):
    parser = analysis_parser()
    prompt = make_analysis_prompt(parser)

    return prompt | RunnableLambda(check_prompt_budget) | model | parser