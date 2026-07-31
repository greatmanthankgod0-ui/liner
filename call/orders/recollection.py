from . import log


def order(observation: str):
    log("recollection.order", observation)


def history(observation: str):
    log("recollection.history", observation)


def customer(observation: str):
    log("recollection.customer", observation)


def payment(observation: str):
    log("recollection.payment", observation)


def shipment(observation: str):
    log("recollection.shipment", observation)


def invoice(observation: str):
    log("recollection.invoice", observation)


def receipt(observation: str):
    log("recollection.receipt", observation)


def tracking(observation: str):
    log("recollection.tracking", observation)


def cache(observation: str):
    log("recollection.cache", observation)


def summary(observation: str):
    log("recollection.summary", observation)
