import os
from dotenv import load_dotenv
from langfuse import Langfuse

load_dotenv("../.env")

langfuse = Langfuse(
    public_key=os.getenv("LANGFUSE_PUBLIC_KEY"),
    secret_key=os.getenv("LANGFUSE_SECRET_KEY"),
    host=os.getenv("LANGFUSE_HOST")
)

if langfuse.auth_check():
    print("Langfuse connection successful!")
else:
    print("Langfuse authentication failed.")

langfuse.flush()