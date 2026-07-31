from . import log


def file(observation: str):
    log("recollection.file", observation)


def filename(observation: str):
    log("recollection.filename", observation)


def upload(observation: str):
    log("recollection.upload", observation)


def history(observation: str):
    log("recollection.history", observation)


def owner(observation: str):
    log("recollection.owner", observation)


def destination(observation: str):
    log("recollection.destination", observation)


def checksum(observation: str):
    log("recollection.checksum", observation)


def metadata(observation: str):
    log("recollection.metadata", observation)


def cache(observation: str):
    log("recollection.cache", observation)


def summary(observation: str):
    log("recollection.summary", observation)
