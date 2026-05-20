# Acts as reusable way to connect to local LLM
# Prevents rewriting initialization code for each agent

from langchain_ollama import ChatOllama

def get_llm():
    return ChatOllama(
        model="llama3.1",
        temperature=0.0,
        format="json"
    )