from . import log


def priority(observation: str):
    log("attention.priority", observation)


def relevance(observation: str):
    log("attention.relevance", observation)


def payment(observation: str):
    log("attention.payment", observation)


def delivery(observation: str):
    log("attention.delivery", observation)


def customer(observation: str):
    log("attention.customer", observation)


def status(observation: str):
    log("attention.status", observation)


def fraud(observation: str):
    log("attention.fraud", observation)


def urgency(observation: str):
    log("attention.urgency", observation)


def importance(observation: str):
    log("attention.importance", observation)


def summary(observation: str):
    log("attention.summary", observation)
