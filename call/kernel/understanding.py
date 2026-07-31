from . import log


def routing(observation: str):
    log("understanding.routing", observation)


def context(observation: str):
    log("understanding.context", observation)


def destination(observation: str):
    log("understanding.destination", observation)


def source(observation: str):
    log("understanding.source", observation)


def signal(observation: str):
    log("understanding.signal", observation)


def packet(observation: str):
    log("understanding.packet", observation)


def relationship(observation: str):
    log("understanding.relationship", observation)


def request(observation: str):
    log("understanding.request", observation)


def conclusion(observation: str):
    log("understanding.conclusion", observation)


def summary(observation: str):
    log("understanding.summary", observation)
