import dotenv
import os

dotenv.load_dotenv()

#Genaral purpose
GROQ_API_KEY = os.getenv('GROK_API_KEY')
GROQ_MODEL_NAME = "llama-3.3-70b-versatile"

#Rag
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
TEXT_EMBEDDING_MODEL = "gemini-embedding-001"
GEMINI_MODEL_NAME = "gemini-3.1-flash-lite"
