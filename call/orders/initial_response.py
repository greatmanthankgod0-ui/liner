from . import log


def accepted(observation: str):
    log("initial_response.accepted", observation)


def rejected(observation: str):
    log("initial_response.rejected", observation)


def pending(observation: str):
    log("initial_response.pending", observation)


def approved(observation: str):
    log("initial_response.approved", observation)


def cancelled(observation: str):
    log("initial_response.cancelled", observation)


def dispatched(observation: str):
    log("initial_response.dispatched", observation)


def completed(observation: str):
    log("initial_response.completed", observation)


def failed(observation: str):
    log("initial_response.failed", observation)


def acknowledge(observation: str):
    log("initial_response.acknowledge", observation)


def summary(observation: str):
    log("initial_response.summary", observation)
