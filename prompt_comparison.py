
from llm_client import LLMClient

llm = LLMClient()

customer_complaint = """
Money was deducted from my bank account,
but my UPI transaction failed.
Please help me get my money back.
"""

# Bad Prompt
bad_prompt = f"""
Summarize this complaint:

{customer_complaint}
"""

# Good Prompt: Five building blocks
good_prompt = f"""
Role:
You are a banking customer support specialist.

Task:
Classify and summarize the customer complaint.

Context:
{customer_complaint}

Constraints:
Do not invent information.
Keep the summary concise.
Set urgency based on the complaint.

Output Format:
Return the following fields:
Category, Urgency, Summary.
"""

print("\n========== BAD PROMPT ==========")
print(llm.generate(bad_prompt))

print("\n========== GOOD PROMPT ==========")
print(llm.generate(good_prompt))
