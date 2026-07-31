from . import log


def upload(observation: str):
    log("reasoning.upload", observation)


def validate(observation: str):
    log("reasoning.validate", observation)


def verify(observation: str):
    log("reasoning.verify", observation)


def store(observation: str):
    log("reasoning.store", observation)


def reject(observation: str):
    log("reasoning.reject", observation)


def quarantine(observation: str):
    log("reasoning.quarantine", observation)


def decision(observation: str):
    log("reasoning.decision", observation)


def recommendation(observation: str):
    log("reasoning.recommendation", observation)


def complete(observation: str):
    log("reasoning.complete", observation)


def summary(observation: str):
    log("reasoning.summary", observation)
