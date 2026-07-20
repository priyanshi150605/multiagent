from agents.faq_agent import faq_agent
from agents.billing_agent import billing_agent
from agents.technical_agent import technical_agent
from agents.complaint_agent import complaint_agent


def detect_intent(message: str) -> str:
    message = message.lower()

    if any(word in message for word in [
        "price", "payment", "bill", "refund", "invoice", "subscription"
    ]):
        return "billing"

    if any(word in message for word in [
        "error", "bug", "issue", "login", "password", "crash", "technical"
    ]):
        return "technical"

    if any(word in message for word in [
        "complaint", "bad", "angry", "service", "problem", "poor"
    ]):
        return "complaint"

    return "faq"


def route_message(message: str):
    intent = detect_intent(message)

    if intent == "billing":
        return billing_agent(message)

    if intent == "technical":
        return technical_agent(message)

    if intent == "complaint":
        return complaint_agent(message)

    return faq_agent(message)