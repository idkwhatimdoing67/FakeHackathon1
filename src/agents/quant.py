from src.schema import GraphState, PortfolioDraft
from src.utils import get_llm
from src.database import retrieve_strategy

# This agent will read the profile, query ChromaDB for baseline and draft specific allocation

def run_quant_strategist(state: GraphState):
    print("--- QUANT STRATEGIST RUNNING ---")
    profile = state["profile"]
    
    # RAG Query: Find baseline strategy
    strategy_doc = retrieve_strategy(profile.risk_tolerance_tier, profile.time_horizon_years)
    
    llm = get_llm()
    structured_llm = llm.with_structured_output(PortfolioDraft)
    
    # Check if this is revision
    # IE: Compliance rejected a prior draft
    
    revision_context = ""
    if state.get("audit") and state["audit"].is_approved == False:
        print(f"Quant Alert: Revising based on Compliance feedback: {state['audit'].rejection_reason}")
        revision_context = f"\nCRITICAL: Your previous draft was rejected. Reason: {state['audit'].rejection_reason}. You MUST fix this in your new draft."
    
    prompt = f"""
    You are a quantitative portfolio strategist. 
    Based on the user profile and the baseline strategy, draft a specific asset allocation.
    
    User Profile:
    - Capital: ${profile.total_capital}
    - Horizon: {profile.time_horizon_years} years
    - Risk Tier: {profile.risk_tolerance_tier}
    - Goals: {profile.specific_goals}
    
    Baseline Strategy (From Knowledge Base):
    {strategy_doc}
    {revision_context}
    
    Draft the allocation. Ensure weights sum to 1.0.
    """
    
    draft = structured_llm.invoke(prompt)
    
    # Increment the revision counter to prevent infinite loops
    current_count = state.get("revision_count", 0)
    
    return {
        "portfolio": draft,
        "revision_count": current_count + 1
    }