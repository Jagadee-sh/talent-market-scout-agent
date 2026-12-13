"""LLM factory - supports Gemini (free tier) or OpenAI. Falls back to None so graph still runs in mock mode."""
import os
from dotenv import load_dotenv
load_dotenv()

def get_llm():
    google = os.getenv("GOOGLE_API_KEY")
    openai = os.getenv("OPENAI_API_KEY")
    model = os.getenv("LLM_MODEL", "gemini-2.0-flash")
    if google:
        try:
            from langchain_google_genai import ChatGoogleGenerativeAI
            return ChatGoogleGenerativeAI(model=model, google_api_key=google, temperature=0)
        except Exception as e:
            print(f"Gemini init failed: {e}")
    if openai:
        try:
            from langchain_openai import ChatOpenAI
            return ChatOpenAI(model="gpt-4o-mini", api_key=openai, temperature=0)
        except Exception as e:
            print(f"OpenAI init failed: {e}")
    return None
