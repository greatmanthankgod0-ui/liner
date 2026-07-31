from . import log


def priority(observation: str):
    log("attention.priority", observation)


def relevance(observation: str):
    log("attention.relevance", observation)


def focus(observation: str):
    log("attention.focus", observation)


def profile(observation: str):
    log("attention.profile", observation)


def identity(observation: str):
    log("attention.identity", observation)


def permission(observation: str):
    log("attention.permission", observation)


def activity(observation: str):
    log("attention.activity", observation)


def importance(observation: str):
    log("attention.importance", observation)


def security(observation: str):
    log("attention.security", observation)


def summary(observation: str):
    log("attention.summary", observation)
