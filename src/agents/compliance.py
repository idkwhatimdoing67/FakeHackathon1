from src.schema import GraphState, ComplianceAudit

def run_compliance_officer(state: GraphState):
    """
    Audits the proposed portfolio using pure deterministic Python.
    No LLM hallucinations allowed here.
    """
    print("--- COMPLIANCE OFFICER RUNNING ---")
    profile = state["profile"]
    portfolio = state["portfolio"]
    
    # 1. Extract the allocation
    allocation = portfolio.asset_allocation
    
    # 2. Sum up all equity exposure
    equity_categories = [
        "Large Cap Equities", 
        "Small Cap Equities", 
        "International Equities", 
        "Emerging Markets"
    ]
    total_equities = sum(val for key, val in allocation.items() if key in equity_categories)
    crypto = allocation.get("Crypto", 0.0)
    
    is_approved = True
    rejection_reason = ""
    
    # 3. Deterministic rules engine
    if profile.risk_tolerance_tier == 'low':
        if total_equities > 0.30:
            is_approved = False
            rejection_reason = f"Strict Rule Violation: Equities are at {total_equities*100}%. Must be under 30%."
        elif crypto > 0:
            is_approved = False
            rejection_reason = "Strict Rule Violation: Crypto is banned for low risk profiles."
            
    elif profile.risk_tolerance_tier == 'medium':
        if total_equities > 0.65:
            is_approved = False
            rejection_reason = f"Strict Rule Violation: Equities are at {total_equities*100}%. Must be under 65%."
        elif crypto > 0.05:
            is_approved = False
            rejection_reason = "Strict Rule Violation: Crypto must be under 5%."
            
    # High risk has no upper limits in our current mock rules
    
    # 4. Generate the exact Pydantic model manually
    audit_result = ComplianceAudit(
        is_approved=is_approved,
        rejection_reason=rejection_reason if not is_approved else None
    )
    
    if audit_result.is_approved:
        print("Compliance: APPROVED (Deterministic Match).")
    else:
        print(f"Compliance: REJECTED. {audit_result.rejection_reason}")
        
    return {"audit": audit_result}