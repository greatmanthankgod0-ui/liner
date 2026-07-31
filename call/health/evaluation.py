from . import log


def availability(observation: str):
    log("evaluation.availability", observation)


def reliability(observation: str):
    log("evaluation.reliability", observation)


def latency(observation: str):
    log("evaluation.latency", observation)


def throughput(observation: str):
    log("evaluation.throughput", observation)


def consistency(observation: str):
    log("evaluation.consistency", observation)


def integrity(observation: str):
    log("evaluation.integrity", observation)


def risk(observation: str):
    log("evaluation.risk", observation)


def severity(observation: str):
    log("evaluation.severity", observation)


def status(observation: str):
    log("evaluation.status", observation)


def summary(observation: str):
    log("evaluation.summary", observation)
