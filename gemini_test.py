from google import genai
import os

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explain DevOps in simple words with one real-life example."
)

print("\nGemini Response:")
print(response.text)

# Token usage
usage = response.usage_metadata

if usage:
    print("\nToken Usage:")
    print("Input Tokens:", usage.prompt_token_count)
    print("Output Tokens:", usage.candidates_token_count)
    print("Total Tokens:", usage.total_token_count)
else:
    print("Token usage information not available.")