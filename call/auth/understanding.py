from . import log

def identity(observation: str):
    log(
        "understanding.identity",
        observation,
    )

def intent(observation: str):
    log(
        "understanding.intent",
        observation,
    )

def context(observation: str):
    log(
        "understanding.context",
        observation,
    )

def permission(observation: str):
    log(
        "understanding.permission",
        observation,
    )

def role(observation: str):
    log(
        "understanding.role",
        observation,
    )

def authentication(observation: str):
    log(
        "understanding.authentication",
        observation,
    )

def authorization(observation: str):
    log(
        "understanding.authorization",
        observation,
    )

def request(observation: str):
    log(
        "understanding.request",
        observation,
    )

def conclusion(observation: str):
    log(
        "understanding.conclusion",
        observation,
    )

def summary(observation: str):
    log(
        "understanding.summary",
        observation,
    )

