import requests

CONTEXT_TIERS = {
    "Small (8K)": 8_000,
    "Standard (128K)": 128_000,
    "Large (200K)": 200_000,
    "Extra-large (1M)": 1_000_000,
}


def estimate_tokens(text):
    return max(1, round(len(text) / 4))


def estimate_cost(tokens):
    return tokens * 3.00 / 1_000_000


def check_tiers(tokens):
    results = {}
    for name, limit in CONTEXT_TIERS.items():
        results[name] = tokens <= limit
    return results


def load_text(source):
    if source.startswith("http"):
        response = requests.get(source, timeout=10)
        response.raise_for_status()
        return response.text
    with open(source, "r", encoding="utf-8") as file:
        return file.read()


def main():
    source = input("File or web address to check: ")

    try:
        text = load_text(source)
    except FileNotFoundError:
        print(f"Could not find {source}. Check the name and try again.")
        return
    except UnicodeDecodeError:
        print(f"{source} doesn't look like a plain text file.")
        return
    except requests.exceptions.RequestException as error:
        print(f"Could not download {source}")
        print(f"Reason: {error}")
        return

    tokens = estimate_tokens(text)
    cost = estimate_cost(tokens)

    print(f"Characters: {len(text)}")
    print(f"Words: {len(text.split())}")
    print(f"Estimated tokens: {tokens}")
    print(f"Estimated cost: ${cost:.6f}")

    for name, fits in check_tiers(tokens).items():
        if fits:
            print(f"{name}: fits")
        else:
            print(f"{name}: TOO BIG")


main()