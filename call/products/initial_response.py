from . import log


def accepted(observation: str):
    log("initial_response.accepted", observation)


def rejected(observation: str):
    log("initial_response.rejected", observation)


def created(observation: str):
    log("initial_response.created", observation)


def updated(observation: str):
    log("initial_response.updated", observation)


def unavailable(observation: str):
    log("initial_response.unavailable", observation)


def pending(observation: str):
    log("initial_response.pending", observation)


def failed(observation: str):
    log("initial_response.failed", observation)


def conflict(observation: str):
    log("initial_response.conflict", observation)


def acknowledge(observation: str):
    log("initial_response.acknowledge", observation)


def summary(observation: str):
    log("initial_response.summary", observation)
