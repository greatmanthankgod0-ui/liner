from . import log


def create(observation: str):
    log("reasoning.create", observation)


def update(observation: str):
    log("reasoning.update", observation)


def delete(observation: str):
    log("reasoning.delete", observation)


def verify(observation: str):
    log("reasoning.verify", observation)


def compare(observation: str):
    log("reasoning.compare", observation)


def decision(observation: str):
    log("reasoning.decision", observation)


def confidence(observation: str):
    log("reasoning.confidence", observation)


def recommendation(observation: str):
    log("reasoning.recommendation", observation)


def conclusion(observation: str):
    log("reasoning.conclusion", observation)


def summary(observation: str):
    log("reasoning.summary", observation)
