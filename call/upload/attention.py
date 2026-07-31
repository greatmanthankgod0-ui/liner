from . import log


def priority(observation: str):
    log("attention.priority", observation)


def relevance(observation: str):
    log("attention.relevance", observation)


def file(observation: str):
    log("attention.file", observation)


def size(observation: str):
    log("attention.size", observation)


def security(observation: str):
    log("attention.security", observation)


def destination(observation: str):
    log("attention.destination", observation)


def validation(observation: str):
    log("attention.validation", observation)


def permission(observation: str):
    log("attention.permission", observation)


def importance(observation: str):
    log("attention.importance", observation)


def summary(observation: str):
    log("attention.summary", observation)
