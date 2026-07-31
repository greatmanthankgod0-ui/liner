from . import log


def validity(observation: str):
    log("evaluation.validity", observation)


def payment(observation: str):
    log("evaluation.payment", observation)


def delivery(observation: str):
    log("evaluation.delivery", observation)


def consistency(observation: str):
    log("evaluation.consistency", observation)


def inventory(observation: str):
    log("evaluation.inventory", observation)


def fraud(observation: str):
    log("evaluation.fraud", observation)


def status(observation: str):
    log("evaluation.status", observation)


def risk(observation: str):
    log("evaluation.risk", observation)


def quality(observation: str):
    log("evaluation.quality", observation)


def summary(observation: str):
    log("evaluation.summary", observation)
