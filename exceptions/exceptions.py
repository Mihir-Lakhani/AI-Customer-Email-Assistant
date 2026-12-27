
class ConfigurationError(RuntimeError):
    pass


class TokenBudgetError(RuntimeError):
    def __init__(self, message: str, token_count: int, max_tokens: int):
        self.message= message
        self.token_count = token_count
        self.max_tokens = max_tokens

        super().__init__(
            f"Token limit exceeded: {token_count}/{max_tokens}"
        )


class GuardrailError(ValueError):
    pass


class OutputValidationError(RuntimeError):
    pass