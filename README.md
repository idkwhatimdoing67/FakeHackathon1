agentic-wealth-manager/
│
├── .venv/                      # Your local Python virtual environment
├── .gitignore                  # Ignore .venv, ChromaDB storage, and temp files
├── requirements.txt            # All our dependencies (langgraph, streamlit, pydantic, chromadb)
├── README.md                   # Hackathon pitch, setup instructions, and architecture diagrams
│
├── data/
│   └── chromadb_store/         # Where our local, in-memory ChromaDB will persist its vectors
│
├── src/
│   ├── __init__.py
│   │
│   ├── schema.py               # Pydantic models (UserProfile, PortfolioDraft, etc.)
│   │
│   ├── database.py             # Script to initialize ChromaDB and inject our dummy strategies
│   │
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── intake.py           # Logic for the Intake Analyst
│   │   ├── quant.py            # Logic for the Quant Strategist (includes RAG query)
│   │   └── compliance.py       # Logic for the Compliance Officer
│   │
│   ├── graph.py                # The LangGraph orchestration loop (routing the agents)
│   │
│   └── utils.py                # Helper functions (e.g., connecting to local Ollama)
│
└── app.py                      # The Streamlit frontend entry point