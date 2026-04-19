from langchain.tools import tool

@tool
def mock_searxng_search(query: str):
    if "ai" in query.lower():
        return "OpenAI launches new model"
    return "No major news"