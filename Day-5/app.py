
import os
from pathlib import Path
from typing import Optional

import chromadb
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from google import genai
from google.genai import types
from langfuse import observe, get_client
from pydantic import BaseModel, Field


# 1. Load environment variables from project root
PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")


# 2. Initialize Gemini
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is not configured")

gemini = genai.Client(api_key=api_key)
MODEL = "gemini-3.5-flash-lite"


# 3. Connect to ChromaDB
chroma_client = chromadb.PersistentClient(
    path=str(PROJECT_ROOT / "Day-3" / "chroma_db")
)

collection = chroma_client.get_collection(
    name="kubernetes_docs"
)


# 4. Initialize Langfuse
langfuse = get_client()


# 5. Create FastAPI application
app = FastAPI(
    title="Document Q&A Agent",
    description="AI agent using RAG, tools and Langfuse",
    version="1.0.0"
)


# 6. Define API request schema
class QuestionRequest(BaseModel):
    question: str = Field(
        min_length=3,
        description="Question about the stored documents"
    )


# 7. Define structured response schema
class AgentAnswer(BaseModel):
    answer: str
    sources: list[str]
    tool_used: Optional[str] = None

#AgentAnswer: --document retrieval function (RAG)
@observe(name="document-retrieval", as_type="retriever")
def retrieve_documents(question: str):

    results = collection.query(
        query_texts=[question],
        n_results=4
    )

    documents = results["documents"][0]
    ids = results["ids"][0]

    # Handle empty retrieval results
    if not documents:
        return [], []

    return documents, ids


#Gemini answer-generation function ---structured answer with source IDs


@observe(name="gemini-answer-generation", as_type="generation")
def generate_answer(question: str, documents: list[str], source_ids: list[str]):

    context = ""

    for source_id, document in zip(source_ids, documents):
        context += f"\nSource ID: {source_id}\n{document}\n"

    prompt = f"""
    You are a Kubernetes troubleshooting assistant.

    Answer the question using ONLY the provided context.

    Rules:
    1. Give a clear and helpful answer.
    2. Do not invent information.
    3. Include relevant source IDs.
    4. If the answer is unavailable, say:
       I don't know based on the provided documents.

    Context:
    {context}

    Question:
    {question}
    """

    response = gemini.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=AgentAnswer
        )
    )

    answer = AgentAnswer.model_validate_json(response.text)

    # Capture token usage in Langfuse
    usage = response.usage_metadata

    if usage:
        langfuse.update_current_generation(
            model=MODEL,
            usage_details={
                "input": usage.prompt_token_count or 0,
                "output": usage.candidates_token_count or 0
            }
        )

    return answer



# Calculator tool from the Day 2 agent exercise
def calculator(a: float, b: float, operation: str):

    if operation == "add":
        return a + b

    elif operation == "subtract":
        return a - b

    elif operation == "multiply":
        return a * b

    elif operation == "divide":
        if b == 0:
            return "Error: Cannot divide by zero"

        return a / b

    else:
        return "Error: Invalid operation"


#Define the Calculator tool for Gemini


# Tell Gemini which tool is available and how to use it
calculator_tool = types.Tool(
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
        )
    ]
)


#Build the Agent Loop


# Agent loop: Gemini decides when to use the calculator
def run_calculator_agent(question: str):

    history = [
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=question)]
        )
    ]

    for step in range(5):

        response = gemini.models.generate_content(
            model=MODEL,
            contents=history,
            config=types.GenerateContentConfig(
                tools=[calculator_tool]
            )
        )

        history.append(response.candidates[0].content)

        # No tool call: Gemini has generated its final answer
        if not response.function_calls:
            return response.text

        # Execute requested tool calls
        for call in response.function_calls:

            if call.name == "calculator":
                result = calculator(**call.args)
            else:
                result = "Error: Unknown tool"

            # Send the tool result back to Gemini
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

    return "Maximum agent steps reached."


# Create the FastAPI endpoints


# Document Q&A endpoint
@app.post("/ask", response_model=AgentAnswer)
def ask_question(request: QuestionRequest):

    try:
        documents, source_ids = retrieve_documents(request.question)

        # Do not generate an answer without relevant documents
        if not documents:
            return AgentAnswer(
                answer="I don't know based on the provided documents.",
                sources=[],
                tool_used=None
            )

        result = generate_answer(
            request.question,
            documents,
            source_ids
        )

        return result

    except Exception as error:
        langfuse.flush()
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


# Calculator tool endpoint
@app.post("/calculate")
def calculate(request: dict):

    question = request.get("question")

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question is required"
        )

    try:
        result = run_calculator_agent(question)

        return {
            "question": question,
            "answer": result,
            "tool_used": "calculator"
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

    finally:
        langfuse.flush()


# Health-check endpoint
@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "service": "Document Q&A Agent"
    }
