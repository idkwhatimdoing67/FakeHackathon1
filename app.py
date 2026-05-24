import streamlit as st
from src.graph import agentic_app

# --- UI Configuration ---
st.set_page_config(page_title="Agentic Wealth", page_icon="🏦", layout="wide")

st.title("🏦 Autonomous Wealth Manager")
st.markdown("""
**The 2026 Hackathon Demo:** A fully local, multi-agent system powered by LangGraph and Ollama. 
Type your financial situation below, and watch the Intake, Quant, and Compliance agents negotiate your optimal portfolio in real-time.
""")

st.divider()

# --- User Input ---
user_input = st.text_area(
    "Describe your financial goals, capital, and risk appetite:",
    placeholder="e.g., I have $15,000. I want to buy a house in 5 years, but I panic easily when the stock market drops.",
    height=100
)

# --- Execution & Display ---
if st.button("Deploy Agents", type="primary"):
    if not user_input.strip():
        st.warning("Please enter a prompt so the agents have something to work with!")
    else:
        # Run the LangGraph state machine
        with st.spinner("🤖 Agents are analyzing, querying ChromaDB, and negotiating..."):
            initial_state = {"user_prompt": user_input, "revision_count": 0}
            
            # This single line kicks off the entire autonomous loop
            final_state = agentic_app.invoke(initial_state)

        st.success("Agentic workflow complete!")
        
        # --- UI Layout: 3 Columns for 3 Agents ---
        col1, col2, col3 = st.columns(3)

        with col1:
            st.subheader("📋 1. Intake Profile")
            st.caption("Extracted by the Intake Analyst")
            profile = final_state.get("profile")
            if profile:
                # FIX: Using dot notation for Pydantic objects instead of .get()
                st.write(f"**Capital:** ${profile.total_capital:,.2f}")
                st.write(f"**Horizon:** {profile.time_horizon_years} years")
                st.write(f"**Risk Tier:** `{profile.risk_tolerance_tier.upper()}`")
                st.info(f"**Goals:** {profile.specific_goals}")
            else:
                st.error("Failed to extract profile.")

        with col2:
            st.subheader("📊 2. Final Portfolio")
            st.caption("Drafted by the Quant Strategist")
            portfolio = final_state.get("portfolio")
            if portfolio:
                st.write(f"**Strategy Match:** {portfolio.strategy_name}")
                
                # Display metrics side-by-side
                m1, m2 = st.columns(2)
                m1.metric("Expected Return", f"{portfolio.expected_annual_return}%")
                m2.metric("Max Drawdown", f"{portfolio.max_drawdown}%")
                
                st.write("**Asset Allocation:**")
                st.bar_chart(portfolio.asset_allocation)
                
                with st.expander("Read Quant's Rationale"):
                    st.write(portfolio.rationale)

        with col3:
            st.subheader("🛡️ 3. Compliance Audit")
            st.caption("Verified by the Compliance Officer")
            audit = final_state.get("audit")
            revision_count = final_state.get("revision_count", 0)
            
            if audit:
                if audit.is_approved:
                    st.success("✅ PASSED: Portfolio strictly meets user risk constraints.")
                else:
                    st.error(f"❌ REJECTED: {audit.rejection_reason}")
            
            # Show the judges how many times the agents had to argue
            st.metric("Internal Agent Revisions", revision_count - 1 if revision_count > 0 else 0)
            if revision_count > 1:
                st.caption("The Quant agent hallucinated a risk violation, but the Compliance agent caught it and forced a rewrite before you saw it.")