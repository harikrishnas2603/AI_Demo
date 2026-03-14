from langchain_core.tools import tool
import wikipedia

# A tool that the research agent will use
@tool
def search_wikipedia_tool(query: str) -> str:
    """Useful to search Wikipedia for facts or events."""
    try:
        # Limit to 1 sentence for the sake of the demo, keeping output readable
        result = wikipedia.summary(query, sentences=2)
        return result
    except wikipedia.exceptions.DisambiguationError as e:
        return f"Query is too ambiguous. Options: {e.options[:5]}"
    except wikipedia.exceptions.PageError:
        return "No Wikipedia page found for that query."
    except Exception as e:
        return f"Error searching Wikipedia: {e}"
