from langgraph.graph import StateGraph, END
from src.schema import GraphState

# These will be imported from our agents folder once we write them
from src.agents.intake import run_intake_analyst
from src.agents.quant import run_quant_strategist
from src.agents.compliance import run_compliance_officer

def route_compliance(state: GraphState):
    """
    Conditional edge logic:
    If Compliance approves, or if we've looped too many times, go to END.
    If Compliance rejects, send back to Quant Strategist.
    """
    audit = state.get("audit")
    
    # Failsafe to prevent infinite loops during the demo
    if state.get("revision_count", 0) > 2:
        return END
        
    if audit and audit.is_approved:
        return END
    else:
        return "quant_node"

def build_graph():
    """Compiles the LangGraph state machine."""
    workflow = StateGraph(GraphState)

    # 1. Add our Agent Nodes
    workflow.add_node("intake_node", run_intake_analyst)
    workflow.add_node("quant_node", run_quant_strategist)
    workflow.add_node("compliance_node", run_compliance_officer)

    # 2. Define the exact flow
    workflow.set_entry_point("intake_node")
    workflow.add_edge("intake_node", "quant_node")
    workflow.add_edge("quant_node", "compliance_node")
    
    # 3. Add the conditional feedback loop
    workflow.add_conditional_edges(
        "compliance_node",
        route_compliance,
        {
            "quant_node": "quant_node",
            END: END
        }
    )

    return workflow.compile()

# The compiled app we will import into our Streamlit UI
agentic_app = build_graph()