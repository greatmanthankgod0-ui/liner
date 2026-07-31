from . import log


def intent(observation: str):
    log("understanding.intent", observation)


def context(observation: str):
    log("understanding.context", observation)


def customer(observation: str):
    log("understanding.customer", observation)


def payment(observation: str):
    log("understanding.payment", observation)


def delivery(observation: str):
    log("understanding.delivery", observation)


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
