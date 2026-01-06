from tavily import TavilyClient
import os
from dotenv import load_dotenv

load_dotenv()

# Initialize Tavily Client
tavily_api_key = os.getenv("TAVILY_API_KEY")
if not tavily_api_key:
    # Fail gracefully or warn if key is missing, though strictly it should be there
    print("Warning: TAVILY_API_KEY not found in environment variables.")

client = TavilyClient(api_key=tavily_api_key)

def search_web(query: str):
    """
    Searches the web for the given query using Tavily.
    Returns a formatted string of results.
    """
    try:
        response = client.search(query=query, max_results=5)
        return "\n".join(
            f"{r['title']} - {r['url']}\n{r['content']}\n" for r in response["results"]
        )
    except Exception as e:
        return f"Error performing search: {str(e)}"
