from . import log


def signal(observation: str):
    log("perception.signal", observation)


def packet(observation: str):
    log("perception.packet", observation)


def target(observation: str):
    log("perception.target", observation)


def source(observation: str):
    log("perception.source", observation)


def route(observation: str):
    log("perception.route", observation)


def subsystem(observation: str):
    log("perception.subsystem", observation)


def heartbeat(observation: str):
    log("perception.heartbeat", observation)


def communication(observation: str):
    log("perception.communication", observation)


def observation(observation: str):
    log("perception.observation", observation)


def summary(observation: str):
    log("perception.summary", observation)
