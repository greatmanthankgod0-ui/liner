from . import log


def file(observation: str):
    log("understanding.file", observation)


def intent(observation: str):
    log("understanding.intent", observation)


def context(observation: str):
    log("understanding.context", observation)


def destination(observation: str):
    log("understanding.destination", observation)


def permission(observation: str):
    log("understanding.permission", observation)


def ownership(observation: str):
    log("understanding.ownership", observation)


def relationship(observation: str):
    log("understanding.relationship", observation)


def validation(observation: str):
    log("understanding.validation", observation)


def conclusion(observation: str):
    log("understanding.conclusion", observation)


def summary(observation: str):
    log("understanding.summary", observation)
