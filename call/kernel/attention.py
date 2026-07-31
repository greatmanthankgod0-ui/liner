from . import log


def priority(observation: str):
    log("attention.priority", observation)


def routing(observation: str):
    log("attention.routing", observation)


def signal(observation: str):
    log("attention.signal", observation)


def packet(observation: str):
    log("attention.packet", observation)


def destination(observation: str):
    log("attention.destination", observation)


def source(observation: str):
    log("attention.source", observation)


def heartbeat(observation: str):
    log("attention.heartbeat", observation)


def queue(observation: str):
    log("attention.queue", observation)


def transport(observation: str):
    log("attention.transport", observation)


def summary(observation: str):
    log("attention.summary", observation)
