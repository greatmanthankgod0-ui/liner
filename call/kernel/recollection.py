from . import log


def signal(observation: str):
    log("recollection.signal", observation)


def history(observation: str):
    log("recollection.history", observation)


def packet(observation: str):
    log("recollection.packet", observation)


def routing(observation: str):
    log("recollection.routing", observation)


def heartbeat(observation: str):
    log("recollection.heartbeat", observation)


def communication(observation: str):
    log("recollection.communication", observation)


def target(observation: str):
    log("recollection.target", observation)


def source(observation: str):
    log("recollection.source", observation)


def cache(observation: str):
    log("recollection.cache", observation)


def summary(observation: str):
    log("recollection.summary", observation)
