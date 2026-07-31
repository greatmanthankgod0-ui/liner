from . import log


def diagnose(observation: str):
    log("reasoning.diagnose", observation)


def recover(observation: str):
    log("reasoning.recover", observation)


def restart(observation: str):
    log("reasoning.restart", observation)


def scale(observation: str):
    log("reasoning.scale", observation)


def verify(observation: str):
    log("reasoning.verify", observation)


def compare(observation: str):
    log("reasoning.compare", observation)


def recommend(observation: str):
    log("reasoning.recommend", observation)


def decision(observation: str):
    log("reasoning.decision", observation)


def conclude(observation: str):
    log("reasoning.conclude", observation)


def summary(observation: str):
    log("reasoning.summary", observation)
