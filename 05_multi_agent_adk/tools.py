import wikipedia

def adk_wikipedia_search(query: str) -> str:
    """A standard python function tool for ADK."""
    print(f"\n   [Tool: adk_wikipedia_search] Querying '{query}'...")
    try:
        result = wikipedia.summary(query, sentences=2)
        return result
    except wikipedia.exceptions.DisambiguationError as e:
        return f"Ambiguous query. Try: {e.options[:3]}"
    except wikipedia.exceptions.PageError:
        return "Not found."
    except Exception as e:
        return f"Error: {e}"
