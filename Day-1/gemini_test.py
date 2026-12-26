
from google import genai
import os

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = "gemini-3.5-flash-lite"

# Standard paid-tier pricing in USD per 1 million tokens
INPUT_PRICE = 0.30
OUTPUT_PRICE = 2.50

response = client.models.generate_content(
    model=MODEL,
    contents="Explain DevOps in simple words with one real-life example."
)

print("\nGemini Response:")
print(response.text)

usage = response.usage_metadata

if usage:
    input_tokens = usage.prompt_token_count or 0
    output_tokens = usage.candidates_token_count or 0
    total_tokens = usage.total_token_count or 0

    input_cost = (input_tokens / 1_000_000) * INPUT_PRICE
    output_cost = (output_tokens / 1_000_000) * OUTPUT_PRICE
    total_cost = input_cost + output_cost

    print("\nToken Usage:")
    print("Input Tokens:", input_tokens)
    print("Output Tokens:", output_tokens)
    print("Total Tokens:", total_tokens)

    print("\nEstimated API Cost (Paid Tier):")
    print(f"Input Cost: ${input_cost:.8f}")
    print(f"Output Cost: ${output_cost:.8f}")
    print(f"Total Cost: ${total_cost:.8f} USD")

else:
    print("Token usage information not available.")
