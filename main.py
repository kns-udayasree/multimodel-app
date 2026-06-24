import os
import time
from dotenv import load_dotenv
from openai import OpenAI

# Load OPENROUTER_API_KEY from .env into os.environ
load_dotenv()

# Point the OpenAI client at OpenRouter's compatible endpoint
client = OpenAI(
    api_key=os.environ["OPENROUTER_API_KEY"],
    base_url="https://openrouter.ai/api/v1",
)

QUESTION = "What is life? Give me an imaginative and poetic, BUT crisp - one line answer"

MODELS = [
    "deepseek/deepseek-r1",
    "qwen/qwen3-30b-a3b",       # Qwen3 30B — closest match to "qwen 3.5-27b" on OpenRouter
]

# USD per million tokens — (input_price, output_price)
PRICES = {
    "deepseek/deepseek-r1": (0.55, 2.19),
    "qwen/qwen3-30b-a3b":   (0.10, 0.40),
}


REQUEST_TIMEOUT = 60  # seconds before a model call is abandoned


def ask(question, model):
    """Send question to model; return (answer, latency_s, in_tokens, out_tokens, cost_usd)."""
    start = time.perf_counter()
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": question}],
        timeout=REQUEST_TIMEOUT,
    )
    latency = time.perf_counter() - start

    answer = response.choices[0].message.content
    usage = response.usage
    in_tok, out_tok = usage.prompt_tokens, usage.completion_tokens

    in_price, out_price = PRICES.get(model, (0, 0))
    cost = (in_tok * in_price + out_tok * out_price) / 1_000_000

    return answer, latency, in_tok, out_tok, cost


PREVIEW_LEN = 160  # characters shown from each answer


def preview(text):
    text = text.replace("\n", " ").strip()
    return text[:PREVIEW_LEN] + "…" if len(text) > PREVIEW_LEN else text


def print_table(question, rows):
    """Print a fixed-width comparison table. rows: list of (model, answer|None, latency, cost, error)."""
    COL_MODEL   = 26
    COL_PREVIEW = 52
    COL_LATENCY =  9
    COL_COST    = 12
    SEP = "  "

    total = COL_MODEL + COL_PREVIEW + COL_LATENCY + COL_COST + len(SEP) * 3
    rule  = "─" * total

    print(f"\nQuestion: {question}\n")
    print(rule)
    print(
        f"{'Model':<{COL_MODEL}}{SEP}"
        f"{'Answer preview':<{COL_PREVIEW}}{SEP}"
        f"{'Latency':>{COL_LATENCY}}{SEP}"
        f"{'Cost (USD)':>{COL_COST}}"
    )
    print(rule)

    for model, answer, latency, cost, error in rows:
        name    = model.split("/")[-1][:COL_MODEL]
        preview_text = f"[ERROR] {error}"[:COL_PREVIEW] if error else preview(answer)[:COL_PREVIEW]
        lat_str = f"{latency:.2f}s"  if latency is not None else "—"
        cost_str= f"${cost:.5f}"     if cost    is not None else "—"

        print(
            f"{name:<{COL_MODEL}}{SEP}"
            f"{preview_text:<{COL_PREVIEW}}{SEP}"
            f"{lat_str:>{COL_LATENCY}}{SEP}"
            f"{cost_str:>{COL_COST}}"
        )

    print(rule)


if __name__ == "__main__":
    print(f"Querying {len(MODELS)} model(s)…")

    results = {}
    for model in MODELS:
        print(f"  {model}…", end=" ", flush=True)
        try:
            results[model] = ask(QUESTION, model)
            print("done")
        except Exception as e:
            results[model] = e
            print(f"error: {e}")

    rows = []
    for model, result in results.items():
        if isinstance(result, Exception):
            rows.append((model, None, None, None, str(result)))
        else:
            answer, latency, in_tok, out_tok, cost = result
            rows.append((model, answer, latency, cost, None))

    print_table(QUESTION, rows)
