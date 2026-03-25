from dotenv import load_dotenv
import os

from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv("configuration/.env")

DEFAULT_AGENT: str = os.getenv("DEFAULT_AGENT", "gemini-2.5-flash")


def get_llm(model_name=DEFAULT_AGENT, temperature=0) -> ChatGoogleGenerativeAI | None:
    if model_name == "gemini-2.5-flash-lite":
        return ChatGoogleGenerativeAI(model=model_name, temperature=temperature, thinking_budget=-1)#, include_thoughts=True)

    elif model_name == "gemini-2.5-flash":
        return ChatGoogleGenerativeAI(model=model_name, temperature=temperature, thinking_budget=-1)
    
    elif model_name == "gemini-3-flash-preview":
        return ChatGoogleGenerativeAI(model=model_name, temperature=temperature, thinking_level="high")
    
    elif model_name == "gemini-3.1-flash-lite-preview":
        return ChatGoogleGenerativeAI(model=model_name, temperature=temperature, thinking_level="high")
