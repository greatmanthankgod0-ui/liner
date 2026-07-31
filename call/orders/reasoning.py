from . import log


def create(observation: str):
    log("reasoning.create", observation)


def update(observation: str):
    log("reasoning.update", observation)


def cancel(observation: str):
    log("reasoning.cancel", observation)


def approve(observation: str):
    log("reasoning.approve", observation)


def reject(observation: str):
    log("reasoning.reject", observation)


def verify(observation: str):
    log("reasoning.verify", observation)


def dispatch(observation: str):
    log("reasoning.dispatch", observation)


def decision(observation: str):
    log("reasoning.decision", observation)


def recommendation(observation: str):
    log("reasoning.recommendation", observation)


def summary(observation: str):
    log("reasoning.summary", observation)
