class ContextManager:

    def __init__(self, context_window=8192):

        if context_window <= 0:
            raise ValueError("Context window must be positive")

        self.context_window = context_window

    def validate_context(
        self,
        input_tokens,
        output_tokens=1024,
        overhead_tokens=0
    ):

        if min(input_tokens, output_tokens, overhead_tokens) < 0:
            raise ValueError("Token counts cannot be negative")

        total_tokens = (
            input_tokens
            + output_tokens
            + overhead_tokens
        )

        remaining_tokens = self.context_window - total_tokens

        return {
            "context_window": self.context_window,
            "input_tokens": input_tokens,
            "reserved_output_tokens": output_tokens,
            "overhead_tokens": overhead_tokens,
            "total_tokens": total_tokens,
            "remaining_tokens": remaining_tokens,
            "is_valid": total_tokens <= self.context_window,
            "utilization_percentage": round(
                total_tokens / self.context_window * 100,
                2
            )
        }

    def get_available_input_tokens(
        self,
        output_tokens=1024,
        overhead_tokens=0
    ):

        if min(output_tokens, overhead_tokens) < 0:
            raise ValueError("Token counts cannot be negative")

        return max(
            0,
            self.context_window - output_tokens - overhead_tokens
        )