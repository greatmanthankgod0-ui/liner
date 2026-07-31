from . import log


def priority(observation: str):
    log("attention.priority", observation)


def relevance(observation: str):
    log("attention.relevance", observation)


def focus(observation: str):
    log("attention.focus", observation)


def availability(observation: str):
    log("attention.availability", observation)


def stock(observation: str):
    log("attention.stock", observation)


def pricing(observation: str):
    log("attention.pricing", observation)


def seller(observation: str):
    log("attention.seller", observation)


def category(observation: str):
    log("attention.category", observation)


def importance(observation: str):
    log("attention.importance", observation)


def summary(observation: str):
    log("attention.summary", observation)
