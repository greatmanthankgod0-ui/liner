from . import log


def request(observation: str):
    log("perception.request", observation)


def status(observation: str):
    log("perception.status", observation)


def uptime(observation: str):
    log("perception.uptime", observation)


def service(observation: str):
    log("perception.service", observation)


def dependency(observation: str):
    log("perception.dependency", observation)


def database(observation: str):
    log("perception.database", observation)


def memory(observation: str):
    log("perception.memory", observation)


def cpu(observation: str):
    log("perception.cpu", observation)


def response(observation: str):
    log("perception.response", observation)


def summary(observation: str):
    log("perception.summary", observation)
