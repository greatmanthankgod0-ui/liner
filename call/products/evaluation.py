from . import log


def validity(observation: str):
    log("evaluation.validity", observation)


def availability(observation: str):
    log("evaluation.availability", observation)


def inventory(observation: str):
    log("evaluation.inventory", observation)


def pricing(observation: str):
    log("evaluation.pricing", observation)


def quality(observation: str):
    log("evaluation.quality", observation)


def consistency(observation: str):
    log("evaluation.consistency", observation)


def supplier(observation: str):
    log("evaluation.supplier", observation)


def risk(observation: str):
    log("evaluation.risk", observation)


def status(observation: str):
    log("evaluation.status", observation)


def summary(observation: str):
    log("evaluation.summary", observation)
