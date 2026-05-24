# Project Debrief: Autonomous Agentic Wealth Manager

**Concept:** A fully localized, multi-agent AI system that simulates an institutional wealth management team. It translates messy user inputs into strict financial profiles, retrieves company-approved investment strategies, drafts portfolios, and rigorously audits them for compliance before presenting the final result.

---

## 1. The Core Architecture (Concept vs. Technical)

The system operates on a "State Machine" model. Instead of a single AI trying to do everything at once, we built an assembly line where specialized workers pass a shared "clipboard" of data down the line.

### The State (The Clipboard)
* **Concept:** A digital manila folder passed from desk to desk. Every worker reads what is in it, adds their specific work, and passes it along.
* **Technical:** `GraphState` (A Python dictionary managed by LangGraph). It holds the raw user prompt, the extracted profile, the drafted portfolio, and the audit results.

### Agent 1: The Intake Analyst (Extraction)
* **Concept:** The receptionist who listens to the user's rambling story, extracts the hard facts (capital, timeline, risk tolerance), and fills out a standardized intake form.
* **Technical:** An Ollama LLM call constrained by a Pydantic schema (`UserProfile`). It forces the AI to output strict JSON (e.g., risk must be exactly "low", "medium", or "high") instead of a conversational paragraph.

### Agent 2: The Quant Strategist (RAG & Generation)
* **Concept:** The math nerd who reads the intake form, pulls the company's official strategy from the filing cabinet, and drafts the exact asset allocation percentages.
* **Technical:** This agent uses **Retrieval-Augmented Generation (RAG)**. It queries our local ChromaDB vector database using the user's risk tier to find the baseline strategy, then uses the LLM (constrained by the `PortfolioDraft` Pydantic schema) to calculate specific weights that sum to 1.0.

### Agent 3: The Compliance Officer (Deterministic Guardrail)
* **Concept:** The strict office bouncer. It ignores the AI's "creativity" and just uses a calculator to check if the Quant's portfolio violates the user's risk limits. If it fails, the bouncer throws the folder back to the Quant for a rewrite.
* **Technical:** Pure, deterministic Python code. We stripped the LLM out of this step because small AI models hallucinate arithmetic. Using standard if/else logic ensures 100% mathematical accuracy when auditing the total equity and crypto percentages.

---

## 2. The Tech Stack

Every tool in this stack was chosen to prioritize build speed, zero cost, and immunity to API rate limits.

| Technology | Role in System | Why We Chose It |
| :--- | :--- | :--- |
| **LangGraph** | Orchestration & Routing | It treats the application as a graph (nodes and edges) rather than a linear script, allowing for complex cyclic loops (like the Compliance agent sending drafts back to the Quant). |
| **Pydantic** | Data Contracts / Type Safety | It enforces strict JSON schemas. It acts as a firewall, preventing AI hallucinations (like outputting text instead of numbers) from crashing the rest of the application. |
| **Ollama (Llama 3.1)** | Local Intelligence Layer | Provides the reasoning engine locally. Zero cost, no internet required, and no API rate limits during a hackathon crunch. |
| **ChromaDB** | Knowledge Base (Vector DB) | An in-memory, open-source database. It allowed us to instantly embed and retrieve mock financial strategies without setting up cloud infrastructure. |
| **Streamlit** | Frontend User Interface | Allowed us to build a professional, reactive web dashboard in pure Python, complete with charts and progress spinners, without writing React or CSS. |

---

## 3. Key Software Engineering Principles Learned

* **Graph Theory Beats Sequential Loops:** By defining the application as a graph, we decoupled the agents. The Quant agent doesn't need to know the Compliance agent exists; it just knows it receives a state and outputs a state. This makes debugging, testing, and scaling infinitely easier than untangling a massive `while` loop.
* **Type Safety is Mandatory for AI:** Connecting an LLM directly to a database or a math function is dangerous. By using Pydantic, we established "Data Contracts." We proved that forcing an AI to adhere to strict data types is the only way to build reliable, production-grade automation.
* **Deterministic Logic > Probabilistic AI (For Math):** LLMs (probabilistic systems) excel at reasoning, extracting context, and parsing natural language. They fail at basic arithmetic and strict rule-following. The hybrid architecture—using AI to draft the portfolio and pure Python to audit it—is the gold standard for safe AI deployment.


## 4. File structure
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