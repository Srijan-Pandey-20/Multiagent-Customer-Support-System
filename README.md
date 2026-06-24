# Multi-Agent Customer Support System (Base from Notebook)

This folder is your original `Customer_Support_Agent_GENAI.ipynb` notebook,
converted into a proper VS Code project structure. **No logic was rewritten**
— every function is copied exactly from its notebook cell. Only two things
changed:

1. The hardcoded Groq API key was removed and replaced with `.env` loading
   (security fix — your original key was exposed in the notebook file and
   should be revoked/regenerated on the Groq console).
2. Code was split across files instead of being in one notebook, so it can
   be imported and run as a normal Python project.

## Folder Structure

```
customer_support_project/
├── .env.example        # rename to .env and add your real key
├── requirements.txt
├── state.py             # State TypedDict (notebook Cell 4)
├── config.py             # LLM setup (notebook Cell 5, key now in .env)
├── agents/
│   ├── __init__.py
│   └── nodes.py          # categorize, analyze_sentiment, handle_*, escalate, route_query (Cell 7)
├── graph.py               # StateGraph wiring + compile (Cell 9 + Cell 11 helper)
├── main.py                # run_customer_support() + test queries (Cells 13–15)
├── data/                  # (empty) — put your FAQ documents here for RAG, Day 2
└── db/                    # (empty) — SQLite ticket DB will go here, Day 3
```

## How to Run

```bash
cd customer_support_project
pip install -r requirements.txt
cp .env.example .env        # then edit .env and paste your Groq key
python main.py
```

## What This Base Currently Does

- Categorizes a query into Technical / Billing / General
- Analyzes sentiment (Positive / Neutral / Negative)
- Routes to a handler based on category, OR escalates if sentiment is Negative
- Returns a plain LLM-generated response (no knowledge base yet)

## What Is STILL Missing (per your original project brief)

These are intentionally left out — add them as planned in Days 2-4:

| Missing Piece | Where to Add It |
|---|---|
| ChromaDB + embeddings (RAG) | Inside `handle_technical/billing/general` in `agents/nodes.py` |
| `urgency` + `resolvable` fields in Triage output | Merge `categorize` into a single JSON-output Triage agent |
| SQLite ticket storage | New `db.py` file, called from `main.py` after every `app.invoke()` |
| Real ticket ID + logging in Escalation Agent | `escalate()` function in `agents/nodes.py` |
| Streamlit/Gradio UI | New `app_ui.py` file, imports `run_customer_support` from `main.py` |

## Visualizing the Graph (Optional)

```python
from graph import save_graph_image
save_graph_image("graph.png")
```
