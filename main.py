def estimate_tokens(text):
    return max(1, round(len(text) / 4))


def estimate_cost(tokens):
    return tokens * 3.00 / 1_000_000


def main():
    text = input("Paste some text: ")
    tokens = estimate_tokens(text)
    cost = estimate_cost(tokens)

    print(f"Characters: {len(text)}")
    print(f"Words: {len(text.split())}")
    print(f"Estimated tokens: {tokens}")
    print(f"Estimated cost: ${cost:.6f}")


main()