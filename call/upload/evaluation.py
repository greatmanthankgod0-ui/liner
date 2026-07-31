from . import log


def validity(observation: str):
    log("evaluation.validity", observation)


def security(observation: str):
    log("evaluation.security", observation)


def integrity(observation: str):
    log("evaluation.integrity", observation)


def permission(observation: str):
    log("evaluation.permission", observation)


def destination(observation: str):
    log("evaluation.destination", observation)


def consistency(observation: str):
    log("evaluation.consistency", observation)


def risk(observation: str):
    log("evaluation.risk", observation)


def status(observation: str):
    log("evaluation.status", observation)


def quality(observation: str):
    log("evaluation.quality", observation)


def summary(observation: str):
    log("evaluation.summary", observation)
