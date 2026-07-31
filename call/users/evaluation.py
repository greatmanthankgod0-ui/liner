from . import log


def identity(observation: str):
    log("evaluation.identity", observation)


def validity(observation: str):
    log("evaluation.validity", observation)


def ownership(observation: str):
    log("evaluation.ownership", observation)


def permission(observation: str):
    log("evaluation.permission", observation)


def status(observation: str):
    log("evaluation.status", observation)


def consistency(observation: str):
    log("evaluation.consistency", observation)


def security(observation: str):
    log("evaluation.security", observation)


def activity(observation: str):
    log("evaluation.activity", observation)


def risk(observation: str):
    log("evaluation.risk", observation)


def summary(observation: str):
    log("evaluation.summary", observation)
