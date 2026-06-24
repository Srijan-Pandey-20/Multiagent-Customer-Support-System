"""
data/faq_data.py
Fictional FAQ knowledge base for "Brightline Telecom" — a made-up company,
used only to power the Resolution Agent's RAG retrieval. Not based on any
real company's actual policies.

Each entry is a short, self-contained paragraph (not a bare Q&A pair),
because embedding models capture meaning better from full sentences with
context than from terse questions. 18 total entries, 6 per category.
"""

faq_data = [
    # ---------------- TECHNICAL (6) ----------------
    {
        "id": "tech_1",
        "category": "Technical",
        "text": (
            "If you are unable to log into your Brightline Telecom account, first "
            "confirm you are using the email address registered at signup. Use the "
            "'Forgot Password' link on the login page to receive a reset link, which "
            "expires after 30 minutes. If the reset email does not arrive within five "
            "minutes, check your spam folder before contacting support."
        ),
    },
    {
        "id": "tech_2",
        "category": "Technical",
        "text": (
            "Slow internet speeds are most commonly caused by router placement, "
            "outdated firmware, or too many connected devices. Restarting your router "
            "by unplugging it for 30 seconds often resolves temporary slowdowns. If "
            "speeds remain below 50 percent of your plan's advertised rate after a "
            "restart, a technician visit may be required."
        ),
    },
    {
        "id": "tech_3",
        "category": "Technical",
        "text": (
            "The Brightline Telecom mobile app requires Android 9.0 or later, or iOS "
            "14 or later. If the app repeatedly crashes on launch, try clearing the "
            "app cache from your phone's settings, or uninstalling and reinstalling "
            "the app, which resolves the majority of reported crash issues."
        ),
    },
    {
        "id": "tech_4",
        "category": "Technical",
        "text": (
            "To set up two-factor authentication on your account, go to Account "
            "Settings, select Security, and enable 2FA using either SMS verification "
            "or an authenticator app. We strongly recommend the authenticator app "
            "method, as SMS-based codes can be delayed during network congestion."
        ),
    },
    {
        "id": "tech_5",
        "category": "Technical",
        "text": (
            "If your device shows 'No Service' despite being in a coverage area, "
            "first toggle Airplane Mode on and off to force a network reconnect. "
            "Persistent 'No Service' errors after this step usually indicate a SIM "
            "card issue, and a free replacement SIM can be requested through the app."
        ),
    },
    {
        "id": "tech_6",
        "category": "Technical",
        "text": (
            "Brightline Telecom's email service supports IMAP and POP3 configuration "
            "for third-party clients like Outlook or Apple Mail. The IMAP server is "
            "imap.brightlinetelecom.example with port 993, and SMTP is "
            "smtp.brightlinetelecom.example with port 587, both requiring SSL/TLS."
        ),
    },

    # ---------------- BILLING (6) ----------------
    {
        "id": "bill_1",
        "category": "Billing",
        "text": (
            "Monthly bills are generated on the same calendar date each month based "
            "on your original signup date, and payment is due within 15 days of the "
            "bill date. A late fee of 2 percent of the outstanding balance is applied "
            "if payment is not received within the grace period."
        ),
    },
    {
        "id": "bill_2",
        "category": "Billing",
        "text": (
            "Refunds for accidental duplicate payments are processed automatically "
            "within 5 to 7 business days back to the original payment method. If a "
            "refund has not appeared after 10 business days, customers should contact "
            "billing support with the transaction reference number for manual review."
        ),
    },
    {
        "id": "bill_3",
        "category": "Billing",
        "text": (
            "You can switch between prepaid and postpaid billing plans once every 90 "
            "days without any switching fee. Any unused prepaid balance at the time "
            "of switching to postpaid is converted into bill credit, applied to your "
            "next two invoices in equal halves."
        ),
    },
    {
        "id": "bill_4",
        "category": "Billing",
        "text": (
            "Auto-pay can be enabled from the Billing tab in account settings, linking "
            "a debit card, credit card, or bank account. Customers enrolled in auto-pay "
            "receive a 3 percent discount on their monthly bill, automatically applied "
            "without needing a promo code."
        ),
    },
    {
        "id": "bill_5",
        "category": "Billing",
        "text": (
            "Disputed charges must be reported within 60 days of the billing date to "
            "be eligible for investigation and potential reversal. After submitting a "
            "dispute, the disputed amount is temporarily frozen and excluded from your "
            "due balance while the investigation, which takes up to 10 business days, is ongoing."
        ),
    },
    {
        "id": "bill_6",
        "category": "Billing",
        "text": (
            "Plan upgrades take effect immediately and are billed on a pro-rated basis "
            "for the remainder of the current cycle. Plan downgrades, however, only "
            "take effect at the start of the next billing cycle to avoid mid-cycle "
            "service interruptions."
        ),
    },

    # ---------------- GENERAL (6) ----------------
    {
        "id": "gen_1",
        "category": "General",
        "text": (
            "Brightline Telecom's customer support is available 24/7 through chat and "
            "phone, while email support responses typically arrive within 24 hours on "
            "weekdays and within 48 hours on weekends and public holidays."
        ),
    },
    {
        "id": "gen_2",
        "category": "General",
        "text": (
            "To close your account permanently, submit a request through the app's "
            "Account Settings page at least 7 days before your next billing cycle to "
            "avoid being charged for an additional month. Closing an account does not "
            "automatically cancel any active installment payments for purchased devices."
        ),
    },
    {
        "id": "gen_3",
        "category": "General",
        "text": (
            "Brightline Telecom retail stores are open from 10 AM to 8 PM, Monday "
            "through Saturday, and from 11 AM to 6 PM on Sundays. Store locator and "
            "live wait-time estimates are available through the 'Find a Store' "
            "section of the mobile app."
        ),
    },
    {
        "id": "gen_4",
        "category": "General",
        "text": (
            "Referral rewards are credited only after the referred friend completes "
            "their first full billing cycle as an active customer. Both the referrer "
            "and the new customer receive equal bill credit, capped at 10 successful "
            "referrals per calendar year."
        ),
    },
    {
        "id": "gen_5",
        "category": "General",
        "text": (
            "Brightline Telecom's privacy policy ensures customer call and browsing "
            "data is never sold to third parties. Aggregated, anonymized network usage "
            "statistics may be shared with infrastructure partners solely to improve "
            "regional network coverage planning."
        ),
    },
    {
        "id": "gen_6",
        "category": "General",
        "text": (
            "Loyalty tier status (Silver, Gold, Platinum) is recalculated annually "
            "based on tenure and average monthly spend over the preceding 12 months. "
            "Higher tiers unlock benefits such as priority support queuing and waived "
            "device replacement fees, up to plan-specific limits."
        ),
    },
]