
import os
from google import genai
from google.genai import types

from day2_tools import calculator, get_order_status

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-3.5-flash-lite"
MAX_STEPS = 5

# Define available tools
tool = types.Tool(
    function_declarations=[
        types.FunctionDeclaration(
            name="calculator",
            description="Perform addition, subtraction, multiplication or division.",
            parameters_json_schema={
                "type": "object",
                "properties": {
                    "a": {"type": "number"},
                    "b": {"type": "number"},
                    "operation": {
                        "type": "string",
                        "enum": ["add", "subtract", "multiply", "divide"]
                    }
                },
                "required": ["a", "b", "operation"]
            }
        ),
        types.FunctionDeclaration(
            name="get_order_status",
            description="Use this tool when the user asks about an order's delivery "
    "or processing status. Pass the exact order ID as an integer. "
    "Returns the current status of that order.", #Check the status of an order using its order ID.
            parameters_json_schema={
                "type": "object",
                "properties": {
                    "order_id": {"type": "integer"}
                },
                "required": ["order_id"]
            }
        )
    ]
)

# Map tool names to Python functions
available_tools = {
    "calculator": calculator,
    "get_order_status": get_order_status
}

def run_agent(user_query):
    history = [
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=user_query)]
        )
    ]

    for step in range(MAX_STEPS):
        print(f"\nAgent Step: {step + 1}")

        response = client.models.generate_content(
            model=MODEL,
            contents=history,
            config=types.GenerateContentConfig(tools=[tool])
        )

        history.append(response.candidates[0].content)

        if not response.function_calls:
            print("\nFinal Answer:")
            print(response.text)
            return

        for call in response.function_calls:
            print(f"Tool selected: {call.name}")
            print(f"Arguments: {call.args}")

            if call.name not in available_tools:
                result = "Error: Unknown tool"
            else:
                result = available_tools[call.name](**call.args)

            print(f"Tool result: {result}")

            history.append(
                types.Content(
                    role="user",
                    parts=[
                        types.Part.from_function_response(
                            name=call.name,
                            response={"result": result}
                        )
                    ]
                )
            )

    print("Maximum steps reached. Agent stopped.")

if __name__ == "__main__":
    query = input("Enter your request: ")
    run_agent(query)
