from . import log

def priority(observation: str):
    log(
        "attention.priority",
        observation,
    )

def relevance(observation: str):
    log(
        "attention.relevance",
        observation,
    )

def focus(observation: str):
    log(
        "attention.focus",
        observation,
    )

def authentication(observation: str):
    log(
        "attention.authentication",
        observation,
    )

def authorization(observation: str):
    log(
        "attention.authorization",
        observation,
    )

def security(observation: str):
    log(
        "attention.security",
        observation,
    )

def verification(observation: str):
    log(
        "attention.verification",
        observation,
    )

def risk(observation: str):
    log(
        "attention.risk",
        observation,
    )

def importance(observation: str):
    log(
        "attention.importance",
        observation,
    )

def summary(observation: str):
    log(
        "attention.summary",
        observation,
    )

