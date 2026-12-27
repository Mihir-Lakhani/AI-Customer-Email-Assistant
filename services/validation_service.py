from langchain_core.exceptions import OutputParserException
from pydantic import ValidationError

from exceptions.exceptions import OutputValidationError


def run_with_retry(chain, inputs, stage):
    feedback = "No previous validation errors."

    for attempt in range(2):
        try:
            return chain.invoke({
                **inputs,
                "feedback": feedback,
            })

        except (OutputParserException, ValidationError) as error:
            if attempt == 1:
                raise OutputValidationError(
                    f"{stage} failed validation twice."
                ) from error

            feedback = (
                "Return valid JSON matching the required schema. "
                "Include all required fields and use allowed values."
            )
