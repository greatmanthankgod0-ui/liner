from . import log

def authenticate(observation: str):
    log(
        "reasoning.authenticate",
        observation,
    )

def authorize(observation: str):
    log(
        "reasoning.authorize",
        observation,
    )

def validate(observation: str):
    log(
        "reasoning.validate",
        observation,
    )

def verify(observation: str):
    log(
        "reasoning.verify",
        observation,
    )

def compare(observation: str):
    log(
        "reasoning.compare",
        observation,
    )

def decision(observation: str):
    log(
        "reasoning.decision",
        observation,
    )

def confidence(observation: str):
    log(
        "reasoning.confidence",
        observation,
    )

def conclusion(observation: str):
    log(
        "reasoning.conclusion",
        observation,
    )

def recommendation(observation: str):
    log(
        "reasoning.recommendation",
        observation,
    )

def summary(observation: str):
    log(
        "reasoning.summary",
        observation,
    )

