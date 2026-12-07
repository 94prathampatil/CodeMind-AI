import argparse

from core.tokenizer import Tokenizer
from core.token_counter import TokenCounter
from core.context_manager import ContextManager
from core.cost_estimator import CostEstimator


def main():

    parser = argparse.ArgumentParser(
        description="CodeMind AI - Token Analysis Engine"
    )

    parser.add_argument("--file", type=str)
    parser.add_argument("--context", type=int, default=8192)
    parser.add_argument("--output", type=int, default=1024)
    parser.add_argument("--overhead", type=int, default=0)

    args = parser.parse_args()

    # Initialize core modules

    tokenizer = Tokenizer()

    token_counter = TokenCounter(tokenizer)

    context_manager = ContextManager(args.context)

    cost_estimator = CostEstimator()

    print("=" * 50)
    print("         CODEMIND AI - TOKEN ENGINE")
    print("=" * 50)

    # Accept text or source code file

    if args.file:

        with open(args.file, "r", encoding="utf-8") as file:
            text = file.read()

    else:
        text = input("\nEnter your text: ")

    # Step 1: Tokenization

    tokens = tokenizer.encode(text)

    print("\n--- TOKENIZATION ---")
    print("Token IDs:", tokens)

    print("\nToken Breakdown:")

    for token in tokenizer.get_token_details(text):

        print(
            f"{token['token_id']} -> "
            f"{repr(token['text'])}"
        )

    # Step 2: Decode tokens

    decoded_text = tokenizer.decode(tokens)

    print("\n--- DECODING ---")
    print("Decoded Text:", decoded_text)

    # Step 3: Token analysis

    analysis = token_counter.analyze_text(text)

    print("\n--- TOKEN ANALYSIS ---")

    print("Characters:", analysis["characters"])
    print("Words:", analysis["words"])
    print("Tokens:", analysis["tokens"])

    # Step 4: Context window validation

    context = context_manager.validate_context(
        input_tokens=analysis["tokens"],
        output_tokens=args.output,
        overhead_tokens=args.overhead
    )

    print("\n--- CONTEXT WINDOW ---")

    print("Context Window:", context["context_window"])
    print("Input Tokens:", context["input_tokens"])
    print("Reserved Output:", context["reserved_output_tokens"])
    print("Overhead Tokens:", context["overhead_tokens"])
    print("Total Tokens:", context["total_tokens"])
    print("Remaining Tokens:", context["remaining_tokens"])
    print("Utilization:", context["utilization_percentage"], "%")

    if context["is_valid"]:
        print("Status: Valid Context")
    else:
        print("Status: Context Window Exceeded")

    # Step 5: Estimate API cost

    cost = cost_estimator.estimate_cost(
        input_tokens=analysis["tokens"] + args.overhead,
        output_tokens=args.output
    )

    print("\n--- ESTIMATED API COST ---")

    print(f"Input Cost: ${cost['input_cost']:.8f}")
    print(f"Output Cost: ${cost['output_cost']:.8f}")
    print(f"Total Cost: ${cost['total_cost']:.8f}")

    print("\n" + "=" * 50)


if __name__ == "__main__":
    main()