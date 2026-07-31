from . import log


def healthy(observation: str):
    log("initial_response.healthy", observation)


def degraded(observation: str):
    log("initial_response.degraded", observation)


def unhealthy(observation: str):
    log("initial_response.unhealthy", observation)


def recovering(observation: str):
    log("initial_response.recovering", observation)


def maintenance(observation: str):
    log("initial_response.maintenance", observation)


def failed(observation: str):
    log("initial_response.failed", observation)


def unavailable(observation: str):
    log("initial_response.unavailable", observation)


def acknowledge(observation: str):
    log("initial_response.acknowledge", observation)


def complete(observation: str):
    log("initial_response.complete", observation)


def summary(observation: str):
    log("initial_response.summary", observation)
