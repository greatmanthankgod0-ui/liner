from . import log


def identity(observation: str):
    log("understanding.identity", observation)


def intent(observation: str):
    log("understanding.intent", observation)


def context(observation: str):
    log("understanding.context", observation)


def ownership(observation: str):
    log("understanding.ownership", observation)


def permission(observation: str):
    log("understanding.permission", observation)


def status(observation: str):
    log("understanding.status", observation)


def relationship(observation: str):
    log("understanding.relationship", observation)


def request(observation: str):
    log("understanding.request", observation)


def conclusion(observation: str):
    log("understanding.conclusion", observation)


def summary(observation: str):
    log("understanding.summary", observation)
