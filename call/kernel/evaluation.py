from . import log


def routing(observation: str):
    log("evaluation.routing", observation)


def integrity(observation: str):
    log("evaluation.integrity", observation)


def consistency(observation: str):
    log("evaluation.consistency", observation)


def destination(observation: str):
    log("evaluation.destination", observation)


def source(observation: str):
    log("evaluation.source", observation)


def transport(observation: str):
    log("evaluation.transport", observation)


def risk(observation: str):
    log("evaluation.risk", observation)


def status(observation: str):
    log("evaluation.status", observation)


def validity(observation: str):
    log("evaluation.validity", observation)


def summary(observation: str):
    log("evaluation.summary", observation)
