import math
from datetime import datetime
from langchain_core.tools import tool

@tool
def calculator_tool(expression: str) -> str:
    """Useful for mathematical calculations. Provide an expression like '2 + 2' or '1523 * 892'."""
    try:
        # We use a safe eval subset here for educational purposes. 
        # CAUTION: eval() is generally unsafe, but fine for a simple offline demo.
        # Alternatively, using basic replacements and math parsing.
        # For this demo, let's keep it extremely simple.
        result = eval(expression, {"__builtins__": None}, {"math": math})
        return str(result)
    except Exception as e:
        return f"Error evaluating expression: {e}"

@tool
def get_current_time_tool(location_or_tz: str = "UTC") -> str:
    """Useful to get the current date and time."""
    now = datetime.now()
    return f"The current time is roughly {now.strftime('%Y-%m-%d %H:%M:%S')}."

# We bundle these into a list that LangGraph will use
all_tools = [calculator_tool, get_current_time_tool]
