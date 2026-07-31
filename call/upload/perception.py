from . import log


def file(observation: str):
    log("perception.file", observation)


def filename(observation: str):
    log("perception.filename", observation)


def extension(observation: str):
    log("perception.extension", observation)


def size(observation: str):
    log("perception.size", observation)


def mime_type(observation: str):
    log("perception.mime_type", observation)


def owner(observation: str):
    log("perception.owner", observation)


def destination(observation: str):
    log("perception.destination", observation)


def request(observation: str):
    log("perception.request", observation)


def upload(observation: str):
    log("perception.upload", observation)


def summary(observation: str):
    log("perception.summary", observation)
