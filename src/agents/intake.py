from src.schema import GraphState, UserProfile
from src.utils import get_llm

# Intake agent will act as the translator from a messy user string to identifying our constraints

def run_intake_analyst(state: GraphState):
    # Reads raw user prompt, extract financial constraints
    
    print("INTAKE ANALYST RUNNING")
    llm = get_llm()
    
    # Bind Pydantic model to force strict JSON output
    structured_llm = llm.with_structured_output(UserProfile)
    
    prompt = f"""
    You are an expert financial intake analyst. 
    Extract the following information from the user's prompt:
    1. Total capital to invest (as a float).
    2. Time horizon in years (as an integer).
    3. Risk tolerance (must be 'low', 'medium', or 'high').
    4. Specific goals (brief summary).
    
    User Prompt: {state['user_prompt']}
    """
    
    # Executes local LLM call
    profile = structured_llm.invoke(prompt)
    
    # Update graph state
    return {"profile": profile}