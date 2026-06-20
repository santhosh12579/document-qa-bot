from pathlib import Path
from dotenv import load_dotenv
import os

env_path = Path(__file__).parent.parent / ".env"

load_dotenv(env_path)

api_key = os.getenv("GEMINI_API_KEY")

print("KEY =", api_key)