from llm_client import LLMClient

# Create LLM client
llm = LLMClient()

# Send prompt
response = llm.generate(
    "Explain what is Kubernetes in simple words."
)

# Print response
print("\nGemini Response:")
print(response)