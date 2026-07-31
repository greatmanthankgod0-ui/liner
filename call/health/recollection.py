from . import log


def history(observation: str):
    log("recollection.history", observation)


def uptime(observation: str):
    log("recollection.uptime", observation)


def restart(observation: str):
    log("recollection.restart", observation)


def failures(observation: str):
    log("recollection.failures", observation)


def logs(observation: str):
    log("recollection.logs", observation)


def metrics(observation: str):
    log("recollection.metrics", observation)


def incidents(observation: str):
    log("recollection.incidents", observation)


def cache(observation: str):
    log("recollection.cache", observation)


def monitoring(observation: str):
    log("recollection.monitoring", observation)


def summary(observation: str):
    log("recollection.summary", observation)
