import chromadb
from chromadb.config import Settings
import json

# Sets up local ChromaDB, creates KB, embeds dummy strategies
# Also provides retrieve_strategy method for Quant Agent

# Initialize local persistent storage
client = chromadb.PersistentClient(path="./data/chromadb_store")
collection = client.get_or_create_collection(name="financial_strategies")

def seed_database():
    # Inject mock strategies into vector DB if empty
    if collection.count() > 0:
        return
    
    strategies = [
        {
            "id": "strat_1",
            "name": "Capital Preservation",
            "risk_tier": "low",
            "description": "Designed for near-term goals. Prioritizes zero principal loss over growth. Max equity exposure: 20%.",
            "baseline_allocation": {"Bonds": 0.70, "Cash": 0.10, "Large Cap Equities": 0.20}
        },
        {
            "id": "strat_2",
            "name": "All-Weather Balanced",
            "risk_tier": "medium",
            "description": "Standard 60/40 split for medium-term horizons. Balances growth with downside protection. Max equity exposure: 60%.",
            "baseline_allocation": {"Bonds": 0.40, "Large Cap Equities": 0.45, "International Equities": 0.15}
        },
        {
            "id": "strat_3",
            "name": "Aggressive Growth Accumulator",
            "risk_tier": "high",
            "description": "Heavy equity tilt for long-term compounding. High volatility expected. Max equity exposure: 95%.",
            "baseline_allocation": {"Large Cap Equities": 0.60, "Emerging Markets": 0.20, "Small Cap Equities": 0.15, "Crypto": 0.05}
        }
    ]
    
    # Add to ChromaDB
    collection.add(
        documents=[json.dumps(s) for s in strategies],
        metadatas=[{"risk": s["risk_tier"], "name": s["name"]} for s in strategies],
        ids=[s["id"] for s in strategies]
    )
    print("Strategy Knowledge Base seeded successfully.")
    
    def retrieve_strategy(risk_tier: str, horizon: int) -> str:
        # Queries ChromaDB for most relevant strategy based on risk
        query_text = f"Find a strategy for {risk_tier} risk tolerance and a {horizon} year time horizon."
        
        results = collection.query(
            query_texts=[query_text],
            n_results=1
        )
        
        if results['documents'] and results['documents'][0]:
            return results['documents'][0][0]
        return "No matching strategy found."
    
    seed_database()