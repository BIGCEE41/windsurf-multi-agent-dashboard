from langchain_openai import ChatOpenAI
from config import OPENAI_API_KEY, MODEL_NAME

def build_llm(temperature: float = 0.2) -> ChatOpenAI:
    return ChatOpenAI(
        api_key=OPENAI_API_KEY,
        model=MODEL_NAME,
        temperature=temperature
    )

researcher_llm = build_llm(temperature=0.3)
summarizer_llm = build_llm(temperature=0.2)
critic_llm = build_llm(temperature=0.1)
