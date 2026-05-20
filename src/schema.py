# Will define JSON structures that the Ollama model will output.
# Defines GraphState dictionary that LangGraph passes between agents

from pydantic import BaseModel, Field
from typing import Dict, List, TypedDict, Optional

# Defines vars for Agents

class UserProfile(BaseModel):
    total_capital: float = Field(description="The total amount of money to invest")
    time_horizon_years: int = Field(description="Years until the money is needed")
    risk_tolerance_tier: str = Field(description="Must be exactly: 'low', 'medium', or 'high'")
    specific_goals: str = Field(description="Summary of the user's financial goals")

class PortfolioDraft(BaseModel):
    strategy_name: str = Field(description="Name of the matched strategy from the Knowledge Base")
    asset_allocation: Dict[str, float] = Field(description="Dictionary of asset classes to percentage weights (must sum to 1.0)")
    expected_annual_return: float = Field(description="Projected annual return percentage")
    max_drawdown: float = Field(description="Maximum expected drop in portfolio value")
    rationale: str = Field(description="Explanation of why these weights were chosen")

class ComplianceAudit(BaseModel):
    is_approved: bool = Field(description="True if the portfolio strictly matches the user's risk tolerance, False otherwise")
    rejection_reason: Optional[str] = Field(description="If rejected, explain exactly which constraint was violated")


# LangGraph State
# Dict is passed from node to node in LangGraph, Agents read and overwrite specific keys
class GraphState(TypedDict):
    user_prompt: str
    profile: Optional[UserProfile]
    portfolio: Optional[PortfolioDraft]
    audit: Optional[ComplianceAudit]
    revision_count: int