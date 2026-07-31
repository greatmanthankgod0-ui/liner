from . import log


def profile(observation: str):
    log("perception.profile", observation)


def username(observation: str):
    log("perception.username", observation)


def email(observation: str):
    log("perception.email", observation)


def phone(observation: str):
    log("perception.phone", observation)


def account(observation: str):
    log("perception.account", observation)


def request(observation: str):
    log("perception.request", observation)


def response(observation: str):
    log("perception.response", observation)


def activity(observation: str):
    log("perception.activity", observation)


def status(observation: str):
    log("perception.status", observation)


def summary(observation: str):
    log("perception.summary", observation)
