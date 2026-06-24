# Multi-Agent Customer Support System

A complete customer support system powered by three specialized AI agents.
A **Triage Agent** classifies each incoming query, a **Resolution Agent**
answers it using a knowledge base (with an LLM general-knowledge fallback
for generic, non-company-specific questions), and an **Escalation Agent**
hands off genuinely complex or unresolvable issues to a human — with full
ticket tracking.

## What This Project Does

Every customer query is processed through the following decision flow:

1. **Triage Agent** — classifies the query into a `category`
   (Technical / Billing / General), analyzes `sentiment`
   (Positive / Neutral / Negative), and judges whether the query is
   `resolvable` by the automated system at all (e.g. account security
   issues, fraud, or repeated unaddressed complaints are flagged as
   not resolvable here, regardless of how calmly they're phrased).

2. **If not resolvable** → the query is escalated immediately.

3. **If resolvable** → it's routed to the matching category handler
   (Technical / Billing / General), which:
   - Searches the knowledge base (ChromaDB + sentence embeddings) for
     relevant FAQ content.
   - **If a relevant match is found** → the LLM generates a reply
     grounded in that retrieved content.
   - **If no relevant match is found** → the system checks whether the
     question is generic enough to answer from general knowledge
     (e.g. "What is the speed of light?") or whether it depends on
     company-specific information the LLM can't know (e.g. "What's
     your refund policy for enterprise accounts?").
     - If generic → the LLM answers directly.
     - If company-specific with no KB coverage → it's escalated.

4. **Any escalation** (from step 2 or step 3) generates a unique ticket
   ID, logs the query, category, sentiment, and escalation reason to a
   SQLite database, and returns a message confirming the handoff to a
   human agent.

Sentiment is tracked and shown to the user/agent as context, but does
**not** by itself trigger escalation — a frustrated customer asking a
routine question is still auto-resolved.

## Tech Stack

| Component | Technology |
|---|---|
| Agent framework / orchestration | LangGraph (`StateGraph`) |
| LLM | Groq (free tier), via `langchain-groq` |
| Knowledge base / RAG | ChromaDB + `sentence-transformers` (`all-MiniLM-L6-v2`) embeddings, local, no extra API cost |
| Ticket storage | SQLite |
| UI | Gradio (`gr.Blocks`, custom CSS) |
| Secrets management | `python-dotenv` (`.env`) |
| Language | Python 3.10+ |

## Folder Structure

```
customer_support_project/
├── .env.example          # rename to .env and add your real Groq API key
├── requirements.txt
├── state.py               # State TypedDict — shared fields across all agent nodes
├── config.py              # LLM client setup, reads the API key from .env
├── agents/
│   ├── __init__.py
│   └── nodes.py           # triage_agent, handle_technical/billing/general,
│                           # llm_general_fallback, escalate, route_query,
│                           # route_after_handler
├── rag/
│   ├── __init__.py
│   └── retriever.py       # ChromaDB client, FAQ ingestion, retrieve_context()
├── data/
│   └── faq_data.py        # 18 FAQ entries (6 each: Technical / Billing / General)
├── db/                     # generated at runtime — SQLite tickets.db,
│                           # ChromaDB's persistent storage (not committed to git)
├── graph.py                # LangGraph wiring: nodes, conditional edges, compile
├── main.py                 # run_customer_support() — single shared entry point
└── app.py                  # Gradio UI, imports run_customer_support from main.py
```

## How to Run

```bash
cd customer_support_project
pip install -r requirements.txt
cp .env.example .env        # then edit .env and paste your real Groq API key
python app.py
```
This opens a local site, usually at `http://127.0.0.1:7860`.

The first run will automatically ingest the FAQ data into ChromaDB
(`ingest_faqs()` runs at startup and skips itself if the data is already
loaded), and will create `db/tickets.db` automatically the first time a
query is escalated.

## Example Queries to Try

| Query | Expected path |
|---|---|
| "Why is my internet so slow lately?" | Knowledge-base match (Technical) |
| "I was charged twice this month" | Knowledge-base match (Billing) |
| "What is the speed of light?" | LLM general-knowledge fallback |
| "My account got hacked and money is missing and support keeps ignoring me" | Escalated at triage stage |
| "Do you offer international roaming in Antarctica research stations?" | Escalated — no KB match, company-specific |

## Visualizing the Graph (Optional)

```python
from graph import save_graph_image
save_graph_image("graph.png")
```