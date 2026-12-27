def check_draft(analysis, draft):
    text = f"{draft.subject} {draft.body}".lower()

    prohibited_phrases = [
        "we will refund",
        "we'll refund",
        "your refund has been processed",
        "we have refunded",
        "we have fixed",
        "we guarantee",
        "by tomorrow",
    ]

    if any(phrase in text for phrase in prohibited_phrases):
        draft.subject = "Re: Your message"
        draft.body = (
            "Thank you for contacting us. "
            "Your request needs human review."
        )
        draft.needs_human_review = True

    if analysis.urgency == "high" or analysis.category in {"billing", "refund"}:
        draft.needs_human_review = True

    return draft
