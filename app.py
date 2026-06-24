"""
Gradio UI for the Multi-Agent Customer Support System.

This connects directly to run_customer_support() in main.py — no agent
logic is duplicated here. Run with:

    python app_ui.py

This opens a local website (usually http://127.0.0.1:7860).
"""

import gradio as gr
from main import run_customer_support
from data.faq_data import faq_data

# ---------------------------------------------------------------------
# Custom CSS — dark dashboard look: query+FAQ on the left,
# analysis results + agent response on the right.
# ---------------------------------------------------------------------
custom_css = """
.gradio-container {
    background-color: #0a0c12 !important;
    font-family: 'Segoe UI', sans-serif;
}

#title-block {
    background: linear-gradient(135deg, #16243e 0%, #1e3a5f 100%);
    border-radius: 14px;
    padding: 22px 24px;
    margin-bottom: 18px;
}

#title-block h1 {
    color: #f5f5f7;
    font-weight: 700;
    margin-bottom: 4px;
}

#title-block p {
    color: #9aa0ac;
    margin-top: 4px;
}

#query-box textarea {
    background-color: #11141c !important;
    color: #f5f5f7 !important;
    border: 1px solid #262a36 !important;
    border-radius: 10px !important;
}

#submit-btn {
    background: linear-gradient(90deg, #6366f1, #818cf8) !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
}

#submit-btn:hover {
    opacity: 0.9 !important;
}

#clear-btn {
    background-color: transparent !important;
    color: #9aa0ac !important;
    border: none !important;
}

/* ---- FAQ section (left column) ---- */
#faq-section-label {
    color: #6b7280;
    font-size: 0.78em;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    margin-top: 18px;
    margin-bottom: 4px;
}

#faq-section .gr-button, #faq-section button {
    background-color: #11141c !important;
    color: #c7d2fe !important;
    border: 1px solid #262a36 !important;
    border-radius: 8px !important;
    text-align: left !important;
    justify-content: flex-start !important;
    padding: 8px 12px !important;
    font-size: 0.92em !important;
    margin-bottom: 6px !important;
}

#faq-section button:hover {
    border-color: #5b9bf5 !important;
    color: #ffffff !important;
}

/* ---- Analysis Results panel (right column) ---- */
.analysis-panel {
    background-color: #11141c;
    border: 1px solid #262a36;
    border-radius: 12px;
    padding: 18px;
}

.panel-label {
    color: #6b7280;
    font-size: 0.78em;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    margin-bottom: 10px;
}

.result-cards-row {
    display: flex;
    gap: 12px;
    margin-bottom: 16px;
}

.result-card {
    flex: 1;
    background-color: #161922;
    border: 1px solid #262a36;
    border-radius: 10px;
    padding: 12px 14px;
}

.result-card-label {
    color: #6b7280;
    font-size: 0.72em;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    margin-bottom: 6px;
}

.result-card-value {
    color: #7da9f5;
    font-weight: 600;
    font-size: 1.05em;
}

.result-card-value.sentiment {
    color: #6bd6c4;
}

.response-box {
    background-color: #0a0c12;
    border: 2px solid #ffffff;
    border-radius: 10px;
    padding: 16px;
    min-height: 140px;
    color: #e5e7eb;
    line-height: 1.6;
}
"""

# ---------------------------------------------------------------------
# Turn FAQ paragraphs into short, real questions a customer would
# actually type — not the raw FAQ statement text.
# ---------------------------------------------------------------------
FAQ_QUESTIONS = [
    "Why is my internet so slow lately?",
    "How do I reset my password?",
    "The app keeps crashing, what should I do?",
    "How do I turn on two-factor authentication?",
    "My phone shows no service, how do I fix it?",
    "What are the IMAP and SMTP settings for email?",
    "When is my monthly bill due?",
    "I was charged twice, how do I get a refund?",
    "Can I switch from postpaid to prepaid?",
    "Is there a discount for setting up auto-pay?",
    "How do I dispute a charge on my bill?",
    "When do plan upgrades and downgrades take effect?",
    "What are your customer support hours?",
    "How do I close my account?",
    "What time do your stores open on Sunday?",
    "How does the referral bonus program work?",
    "Do you sell my data to third parties?",
    "How is my loyalty tier calculated?",
]


def handle_query(query: str):
    """Calls the existing backend pipeline and returns (category, sentiment, response)."""
    if not query or not query.strip():
        return (
            "<div class='result-card'><div class='result-card-label'>Category</div><div class='result-card-value'>—</div></div>",
            "<div class='result-card'><div class='result-card-label'>Sentiment</div><div class='result-card-value sentiment'>—</div></div>",
            "<div class='response-box'>Please enter a query first.</div>",
        )

    result = run_customer_support(query)

    category = result.get("category", "N/A").strip()
    sentiment = result.get("sentiment", "N/A").strip()
    response = result.get("response", "N/A").strip()

    category_html = f"""
    <div class="result-card">
        <div class="result-card-label">Category</div>
        <div class="result-card-value">{category}</div>
    </div>
    """
    sentiment_html = f"""
    <div class="result-card">
        <div class="result-card-label">Sentiment</div>
        <div class="result-card-value sentiment">{sentiment}</div>
    </div>
    """
    response_html = f"<div class='response-box'>{response}</div>"

    return category_html, sentiment_html, response_html


def fill_query(question):
    return question


with gr.Blocks(css=custom_css, title="Customer Support Assistant") as demo:
    with gr.Column(elem_id="title-block"):
        gr.Markdown("# Customer Support Assistant")
        gr.Markdown("How can we help you today?")

    with gr.Row():
        # ---------------- LEFT COLUMN: input + FAQ ----------------
        with gr.Column(scale=1):
            query_input = gr.Textbox(
                label="Your Query",
                placeholder="e.g. My internet connection is gone, can you help me?",
                lines=3,
                elem_id="query-box",
            )

            with gr.Row():
                submit_btn = gr.Button("Submit Query →", elem_id="submit-btn")
                clear_btn = gr.Button("Clear", elem_id="clear-btn")

            gr.Markdown("FAQ", elem_id="faq-section-label")
            with gr.Column(elem_id="faq-section"):
                faq_buttons = [gr.Button(q, size="sm") for q in FAQ_QUESTIONS]

        # ---------------- RIGHT COLUMN: analysis + response ----------------
        with gr.Column(scale=1):
            with gr.Column(elem_classes="analysis-panel"):
                gr.Markdown("Analysis Results", elem_classes="panel-label")
                with gr.Row(elem_classes="result-cards-row"):
                    category_output = gr.HTML()
                    sentiment_output = gr.HTML()

                gr.Markdown("Agent Response", elem_classes="panel-label")
                response_output = gr.HTML()

    submit_btn.click(
        fn=handle_query, inputs=query_input,
        outputs=[category_output, sentiment_output, response_output],
    )
    query_input.submit(
        fn=handle_query, inputs=query_input,
        outputs=[category_output, sentiment_output, response_output],
    )
    clear_btn.click(fn=lambda: "", outputs=query_input)

    for btn in faq_buttons:
        btn.click(fn=fill_query, inputs=gr.State(btn.value), outputs=query_input)


if __name__ == "__main__":
    demo.launch()