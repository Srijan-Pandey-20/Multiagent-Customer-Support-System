"""
Entry point to run the customer support workflow from the terminal.
(Same logic as notebook Cells 13–15.)
"""

from typing import Dict
from graph import app
from rag.retriever import ingest_faqs

ingest_faqs()


def run_customer_support(query: str) -> Dict[str, str]:
    results = app.invoke({"query": query})
    return {
        "category": results["category"],
        "sentiment": results["sentiment"],
        "response": results["response"],
    }


if __name__ == "__main__":
    test_queries = [
        "My internet connection is gone it's not working, Can you help me?",
        "where can i find my receipt",
    ]

    for query in test_queries:
        result = run_customer_support(query)
        print(f"Query: {query}")
        print(f"Category: {result['category']}")
        print(f"Sentiment: {result['sentiment']}")
        print(f"Response: {result['response']}")
        print("\n")
