from . import log


def profile(observation: str):
    log("recollection.profile", observation)


def username(observation: str):
    log("recollection.username", observation)


def email(observation: str):
    log("recollection.email", observation)


def phone(observation: str):
    log("recollection.phone", observation)


def history(observation: str):
    log("recollection.history", observation)


def preferences(observation: str):
    log("recollection.preferences", observation)


def roles(observation: str):
    log("recollection.roles", observation)


def permissions(observation: str):
    log("recollection.permissions", observation)


def cache(observation: str):
    log("recollection.cache", observation)


def summary(observation: str):
    log("recollection.summary", observation)
