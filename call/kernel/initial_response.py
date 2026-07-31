from . import log


def accepted(observation: str):
    log("initial_response.accepted", observation)


def queued(observation: str):
    log("initial_response.queued", observation)


def dispatched(observation: str):
    log("initial_response.dispatched", observation)


def delivered(observation: str):
    log("initial_response.delivered", observation)


def redirected(observation: str):
    log("initial_response.redirected", observation)


def rejected(observation: str):
    log("initial_response.rejected", observation)


def failed(observation: str):
    log("initial_response.failed", observation)


def acknowledge(observation: str):
    log("initial_response.acknowledge", observation)


def complete(observation: str):
    log("initial_response.complete", observation)


def summary(observation: str):
    log("initial_response.summary", observation)
