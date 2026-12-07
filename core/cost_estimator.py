class CostEstimator:

    def __init__(
        self,
        input_price_per_million=2.0,
        output_price_per_million=8.0
    ):

        if min(
            input_price_per_million,
            output_price_per_million
        ) < 0:
            raise ValueError("Prices cannot be negative")

        self.input_price = input_price_per_million
        self.output_price = output_price_per_million

    def estimate_cost(self, input_tokens, output_tokens):

        if min(input_tokens, output_tokens) < 0:
            raise ValueError("Token counts cannot be negative")

        input_cost = (
            input_tokens / 1_000_000
        ) * self.input_price

        output_cost = (
            output_tokens / 1_000_000
        ) * self.output_price

        total_cost = input_cost + output_cost

        return {
            "input_cost": round(input_cost, 8),
            "output_cost": round(output_cost, 8),
            "total_cost": round(total_cost, 8),
            "currency": "USD"
        }