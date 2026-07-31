from . import log


def context(observation: str):
    log("understanding.context", observation)


def availability(observation: str):
    log("understanding.availability", observation)


def dependency(observation: str):
    log("understanding.dependency", observation)


def performance(observation: str):
    log("understanding.performance", observation)


def bottleneck(observation: str):
    log("understanding.bottleneck", observation)


def relationship(observation: str):
    log("understanding.relationship", observation)


def diagnosis(observation: str):
    log("understanding.diagnosis", observation)


def request(observation: str):
    log("understanding.request", observation)


def conclusion(observation: str):
    log("understanding.conclusion", observation)


def summary(observation: str):
    log("understanding.summary", observation)
