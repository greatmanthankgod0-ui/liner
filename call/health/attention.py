from . import log


def priority(observation: str):
    log("attention.priority", observation)


def relevance(observation: str):
    log("attention.relevance", observation)


def availability(observation: str):
    log("attention.availability", observation)


def performance(observation: str):
    log("attention.performance", observation)


def latency(observation: str):
    log("attention.latency", observation)


def errors(observation: str):
    log("attention.errors", observation)


def resources(observation: str):
    log("attention.resources", observation)


def stability(observation: str):
    log("attention.stability", observation)


def importance(observation: str):
    log("attention.importance", observation)


def summary(observation: str):
    log("attention.summary", observation)
