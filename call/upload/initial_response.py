from . import log


def accepted(observation: str):
    log("initial_response.accepted", observation)


def rejected(observation: str):
    log("initial_response.rejected", observation)


def uploaded(observation: str):
    log("initial_response.uploaded", observation)


def pending(observation: str):
    log("initial_response.pending", observation)


def failed(observation: str):
    log("initial_response.failed", observation)


def unauthorized(observation: str):
    log("initial_response.unauthorized", observation)


def invalid(observation: str):
    log("initial_response.invalid", observation)


def acknowledge(observation: str):
    log("initial_response.acknowledge", observation)


def complete(observation: str):
    log("initial_response.complete", observation)


def summary(observation: str):
    log("initial_response.summary", observation)
