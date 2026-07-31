from . import log


def product(observation: str):
    log("understanding.product", observation)


def context(observation: str):
    log("understanding.context", observation)


def ownership(observation: str):
    log("understanding.ownership", observation)


def availability(observation: str):
    log("understanding.availability", observation)


def pricing(observation: str):
    log("understanding.pricing", observation)


def inventory(observation: str):
    log("understanding.inventory", observation)


def relationship(observation: str):
    log("understanding.relationship", observation)


def request(observation: str):
    log("understanding.request", observation)


def conclusion(observation: str):
    log("understanding.conclusion", observation)


def summary(observation: str):
    log("understanding.summary", observation)
