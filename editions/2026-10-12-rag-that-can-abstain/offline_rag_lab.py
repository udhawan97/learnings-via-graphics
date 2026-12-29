"""Dependency-free retrieval/abstention teaching demo. NOT an LLM or production RAG system.

Run: python3 offline_rag_lab.py
Test: python3 -m unittest -v test_offline_rag_lab.py
"""

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Document:
    doc_id: str
    title: str
    text: str


DOCUMENTS = (
    Document("POL-001", "Refund eligibility", "A customer may request a refund within 30 days of purchase. A receipt is required."),
    Document("POL-002", "Payment processing", "Approved refunds return to the original payment method within five to ten business days."),
    Document("ACC-003", "Account access", "To reset a password, request a reset link from the sign-in page."),
)

STOPWORDS = {"a", "an", "and", "are", "can", "do", "for", "from", "how", "i", "in", "is", "of", "on", "or", "our", "the", "to", "we", "what", "when", "within", "your"}
MIN_QUERY_COVERAGE = 0.4
CLARIFY = "NEEDS CLARIFICATION — add a specific action or constraint to the question."
ABSTAIN = "NOT ENOUGH EVIDENCE — ask a human or search an authorized source."


def tokens(text: object) -> set[str]:
    """Return toy exact-word tokens; malformed question data has no terms."""
    if type(text) is not str:
        return set()
    return set(re.findall(r"[a-z0-9]+", text.lower())) - STOPWORDS


def _authorized_ids(allowed_ids: object) -> set[str]:
    """Accept only a built-in set of string IDs; malformed access data fails closed."""
    if type(allowed_ids) is not set:
        return set()
    if any(type(doc_id) is not str for doc_id in allowed_ids):
        return set()
    current_ids = {doc.doc_id for doc in DOCUMENTS}
    return set(allowed_ids) & current_ids


def retrieve(question: object, allowed_ids: set[str], *, min_overlap: int = 2):
    """Filter before scoring; abstain on weak or ambiguous top matches."""
    if type(min_overlap) is not int or min_overlap < 1:
        raise ValueError("min_overlap must be an integer of at least 1")
    if type(question) is not str:
        return None
    authorized_ids = _authorized_ids(allowed_ids)
    eligible = [doc for doc in DOCUMENTS if doc.doc_id in authorized_ids]
    match = _best_match(question, eligible, min_overlap)
    if match is None:
        return None

    # A high total overlap can hide a second, unsupported question. Ignore
    # punctuation alone (like "?!"), but keep vague follow-ups like "What?".
    parts = [part for part in question.split("?") if any(c.isalnum() for c in part)]
    if len(parts) > 1:
        for part in parts:
            if _best_match(part, eligible, min_overlap) != match:
                return None
    return match


def _best_match(question: str, eligible: list[Document], min_overlap: int) -> Document | None:
    """Apply the same lexical gates to the full input and to each question."""
    terms = tokens(question)
    ranked = sorted(
        ((len(terms & tokens(doc.text + " " + doc.title)), doc) for doc in eligible),
        key=lambda item: (-item[0], item[1].doc_id),
    )
    if not ranked or ranked[0][0] < min_overlap:
        return None
    if ranked[0][0] / len(terms) < MIN_QUERY_COVERAGE:
        return None
    multi_part = re.search(r"(?:\b(?:and|also|plus)\b|;)", question.lower())
    if len(ranked) > 1 and (
        ranked[0][0] == ranked[1][0]
        or (multi_part and ranked[1][0] >= min_overlap)
    ):
        # One returned passage must not stand in for a multi-document answer.
        return None
    return ranked[0][1]


def answer(question: object, allowed_ids: set[str]) -> str:
    """Return evidence, request specificity, or abstain safely."""
    authorized_ids = _authorized_ids(allowed_ids)
    if not authorized_ids:
        return ABSTAIN
    if len(tokens(question)) < 2:
        return CLARIFY
    match = retrieve(question, authorized_ids)
    if not match:
        return ABSTAIN
    return f"EVIDENCE [{match.doc_id}] {match.text}"


if __name__ == "__main__":
    permitted = {doc.doc_id for doc in DOCUMENTS}
    for question in (
        "What is the refund request window?",
        "refund",
        "What is the enterprise contract cancellation penalty?",
    ):
        print(f"Q: {question}\nA: {answer(question, permitted)}\n")
