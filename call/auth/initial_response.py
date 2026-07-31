from . import log

def accepted(observation: str):
    log(
        "initial_response.accepted",
        observation,
    )

def rejected(observation: str):
    log(
        "initial_response.rejected",
        observation,
    )

def unauthorized(observation: str):
    log(
        "initial_response.unauthorized",
        observation,
    )

def forbidden(observation: str):
    log(
        "initial_response.forbidden",
        observation,
    )

def challenge(observation: str):
    log(
        "initial_response.challenge",
        observation,
    )

def retry(observation: str):
    log(
        "initial_response.retry",
        observation,
    )

def pending(observation: str):
    log(
        "initial_response.pending",
        observation,
    )

def redirect(observation: str):
    log(
        "initial_response.redirect",
        observation,
    )

def acknowledge(observation: str):
    log(
        "initial_response.acknowledge",
        observation,
    )

def summary(observation: str):
    log(
        "initial_response.summary",
        observation,
    )

