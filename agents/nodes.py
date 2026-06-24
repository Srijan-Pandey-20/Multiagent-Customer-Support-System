"""
Node functions for the LangGraph workflow.
(Exact logic from notebook Cell 7 — categorize, analyze_sentiment,
handle_technical, handle_billing, handle_general, escalate, route_query.
Only change: imports point to state.py and config.py instead of being
inline in a notebook cell.)
"""
import uuid
import sqlite3
import datetime
from langchain_core.prompts import ChatPromptTemplate
from rag.retriever import retrieve_context

from state import State
from config import llm
import re
import json


def triage_agent(state: State) -> State:
    prompt = ChatPromptTemplate.from_template(
    "You are a triage agent for a customer support system. "
    "Analyze the following customer query and classify it.\n\n"
    "Query: {query}\n\n"
    "Respond with ONLY valid JSON, no other text, in exactly this format:\n"
    '{{"category": "Technical" or "Billing" or "General", '
    '"sentiment": "Positive" or "Neutral" or "Negative", '
    '"resolvable": true or false}}\n\n'
    'Guidance for "resolvable":\n'
    'Mark resolvable: false for queries involving: account security breaches or '
    'hacking, fraud, unauthorized access, legal threats or complaints, repeated '
    'unaddressed complaints ("keeps ignoring me", "still not fixed after multiple tries"), '
    'or anything suggesting the customer has already tried normal channels without success.\n'
    'Mark resolvable: true for routine, single-issue requests — billing disputes, '
    'refund requests, password resets, slow internet, general questions about policies '
    'or hours — even if the customer sounds frustrated or angry.\n\n'
    'Example: "My account got hacked and money is missing and support keeps ignoring me" '
    '-> resolvable: false (security breach + repeated unaddressed complaint)\n'
    'Example: "Why is my internet so slow, this is ridiculous!" '
    '-> resolvable: true (routine technical issue, angry tone only)\n'
    'Example: "I was charged twice this month" '
    '-> resolvable: true (routine billing dispute)\n'
    'Example: "I want to file a legal complaint against your company for fraud" '
    '-> resolvable: false (legal threat)'
)
    chain = prompt | llm
    raw = chain.invoke({"query": state["query"]}).content

    # Strip markdown code fences if the LLM wraps JSON in ```json ... ```
    cleaned = re.sub(r"```json|```", "", raw).strip()

    try:
        result = json.loads(cleaned)
    except json.JSONDecodeError:
        # Fallback if the LLM didn't return valid JSON at all
        result = {"category": "General", "sentiment": "Neutral", "resolvable": True}

    # Normalize category (same whitelist pattern as before)
    valid_categories = ["Technical", "Billing", "General"]
    category = next(
        (c for c in valid_categories if c.lower() == str(result.get("category", "")).strip().lower()),
        "General"
    )

    # Normalize sentiment
    valid_sentiments = ["Positive", "Neutral", "Negative"]
    sentiment = next(
        (s for s in valid_sentiments if s.lower() in str(result.get("sentiment", "")).strip().lower()),
        "Neutral"
    )

    # Normalize resolvable (handle if LLM returns string "true"/"false" instead of bool)
    raw_resolvable = result.get("resolvable", True)
    if isinstance(raw_resolvable, str):
        resolvable = raw_resolvable.strip().lower() == "true"
    else:
        resolvable = bool(raw_resolvable)

    return {"category": category, "sentiment": sentiment, "resolvable": resolvable}

def llm_general_fallback(state: State, query: str) -> dict:
    prompt = ChatPromptTemplate.from_template(
        "A customer asked the following support query, and there was no relevant "
        "information found in our knowledge base for it.\n\n"
        "Query: {query}\n\n"
        "Attempt to answer it using your general knowledge, but ONLY if you can "
        "answer confidently and the question does NOT depend on this specific "
        "company's policies, offerings, pricing, or services.\n\n"
        "IMPORTANT: questions phrased as 'Do you offer...', 'What is your policy on...', "
        "'Can I get...', or anything asking what THIS company provides, are ALWAYS "
        "company-specific, even if you happen to know general facts related to the topic. "
        "Do not answer using general facts as a substitute for the company's actual policy.\n\n"
        "Respond with ONLY valid JSON in this exact format:\n"
        '{{"can_answer": true or false, "answer": "your answer text, or empty string if can_answer is false"}}\n\n'
        'Example: "Do you offer international roaming in Antarctica?" '
        '-> can_answer: false (asks what THIS company offers, regardless of general feasibility)\n'
        'Example: "What is the speed of light?" '
        '-> can_answer: true (pure general knowledge, no company dependency)\n'
        'Example: "What\'s your policy on data privacy?" '
        '-> can_answer: false (asks about company-specific policy)\n'
        'Example: "How do I convert Celsius to Fahrenheit?" '
        '-> can_answer: true (pure general knowledge)'
    )
    chain = prompt | llm
    raw = chain.invoke({"query": query}).content
    cleaned = re.sub(r"```json|```", "", raw).strip()

    try:
        result = json.loads(cleaned)
    except json.JSONDecodeError:
        result = {"can_answer": False, "answer": ""}

    can_answer = result.get("can_answer", False)
    if isinstance(can_answer, str):
        can_answer = can_answer.strip().lower() == "true"

    return {"can_answer": bool(can_answer), "answer": result.get("answer", "")}


def handle_technical(state):
      context = retrieve_context(state["query"], category="Technical", k=3)

      if context == "No relevant FAQ context found.":
        fallback = llm_general_fallback(state, state["query"])
        if fallback["can_answer"]:
            return {
                "response": fallback["answer"],
                "source": "llm_general",
                "escalate_needed": False,
            }
        else:
            return {
                "response": "",
                "source": "none",
                "escalate_needed": True,
            }

      prompt = ChatPromptTemplate.from_template(
        "Using this context:\n{context}\n\nAnswer the customer query: {query}"
    )
      chain = prompt | llm
      response = chain.invoke({"context": context, "query": state["query"]}).content
      return {"response": response, "source": "rag", "escalate_needed": False}


def handle_billing(state: State) -> State:
      context = retrieve_context(state["query"], category="Billing", k=3)

      if context == "No relevant FAQ context found.":
        fallback = llm_general_fallback(state, state["query"])
        if fallback["can_answer"]:
            return {
                "response": fallback["answer"],
                "source": "llm_general",
                "escalate_needed": False,
            }
        else:
            return {
                "response": "",
                "source": "none",
                "escalate_needed": True,
            }

      prompt = ChatPromptTemplate.from_template(
        "Using this context:\n{context}\n\nAnswer the customer query: {query}"
    )
      chain = prompt | llm
      response = chain.invoke({"context": context, "query": state["query"]}).content
      return {"response": response, "source": "rag", "escalate_needed": False}


def handle_general(state: State) -> State:
      context = retrieve_context(state["query"], category="General", k=3)

      if context == "No relevant FAQ context found.":
        fallback = llm_general_fallback(state, state["query"])
        if fallback["can_answer"]:
            return {
                "response": fallback["answer"],
                "source": "llm_general",
                "escalate_needed": False,
            }
        else:
            return {
                "response": "",
                "source": "none",
                "escalate_needed": True,
            }

      prompt = ChatPromptTemplate.from_template(
        "Using this context:\n{context}\n\nAnswer the customer query: {query}"
    )
      chain = prompt | llm
      response = chain.invoke({"context": context, "query": state["query"]}).content
      return {"response": response, "source": "rag", "escalate_needed": False}


def save_ticket(ticket_id, query, category, sentiment, resolvable, reason):
    conn = sqlite3.connect("db/tickets.db")
    conn.execute("""CREATE TABLE IF NOT EXISTS tickets (
        ticket_id TEXT PRIMARY KEY,
        query TEXT,
        category TEXT,
        sentiment TEXT,
        resolvable BOOLEAN,
        reason TEXT,
        timestamp DATETIME
    )""")
    conn.execute(
        "INSERT INTO tickets VALUES (?,?,?,?,?,?,?)",
        (ticket_id, query, category, sentiment, resolvable, reason, datetime.datetime.now())
    )
    conn.commit()
    conn.close()


def escalate(state: State) -> State:
    ticket_id = str(uuid.uuid4())[:8]

    if not state.get("resolvable", True):
        reason = "Triage assessed this query as too complex to auto-resolve."
    else:
        reason = "No relevant knowledge base match, and the query requires company-specific information beyond general knowledge."

    save_ticket(
        ticket_id=ticket_id,
        query=state["query"],
        category=state.get("category", ""),
        sentiment=state.get("sentiment", ""),
        resolvable=state.get("resolvable", True),
        reason=reason,
    )

    response = f"This query has been escalated to a human agent. Ticket ID: #{ticket_id}. Reason: {reason}"
    return {"response": response, "escalated": True, "ticket_id": ticket_id}

def route_query(state: State) -> str:
    if not state.get("resolvable", True):
        return "escalate"
    elif state["category"] == "Technical":
        return "handle_technical"
    elif state["category"] == "Billing":
        return "handle_billing"
    else:
        return "handle_general"

def route_query(state: State) -> str:
    if not state.get("resolvable", True):
        return "escalate"
    elif state["category"] == "Technical":
        return "handle_technical"
    elif state["category"] == "Billing":
        return "handle_billing"
    else:
        return "handle_general"
    
def route_after_handler(state: State) -> str:
    if state.get("escalate_needed", False):
        return "escalate"
    return "end"    
