from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Groq API Key
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Model Configuration
MODEL_NAME = "openai/gpt-oss-120b"

TEMPERATURE = 0
