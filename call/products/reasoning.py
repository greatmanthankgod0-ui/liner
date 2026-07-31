from . import log


def create(observation: str):
    log("reasoning.create", observation)


def update(observation: str):
    log("reasoning.update", observation)


def delete(observation: str):
    log("reasoning.delete", observation)


def restock(observation: str):
    log("reasoning.restock", observation)


def compare(observation: str):
    log("reasoning.compare", observation)


def recommend(observation: str):
    log("reasoning.recommend", observation)


def classify(observation: str):
    log("reasoning.classify", observation)


def decision(observation: str):
    log("reasoning.decision", observation)


def conclusion(observation: str):
    log("reasoning.conclusion", observation)


def summary(observation: str):
    log("reasoning.summary", observation)
