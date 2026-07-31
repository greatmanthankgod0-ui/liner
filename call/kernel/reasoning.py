from . import log


def dispatch(observation: str):
    log("reasoning.dispatch", observation)


def broadcast(observation: str):
    log("reasoning.broadcast", observation)


def redirect(observation: str):
    log("reasoning.redirect", observation)


def verify(observation: str):
    log("reasoning.verify", observation)


def synchronize(observation: str):
    log("reasoning.synchronize", observation)


def coordinate(observation: str):
    log("reasoning.coordinate", observation)


def decision(observation: str):
    log("reasoning.decision", observation)


def recommendation(observation: str):
    log("reasoning.recommendation", observation)


def execute(observation: str):
    log("reasoning.execute", observation)


def summary(observation: str):
    log("reasoning.summary", observation)
