from . import log


def order(observation: str):
    log("perception.order", observation)


def order_id(observation: str):
    log("perception.order_id", observation)


def customer(observation: str):
    log("perception.customer", observation)


def product(observation: str):
    log("perception.product", observation)


def quantity(observation: str):
    log("perception.quantity", observation)


def amount(observation: str):
    log("perception.amount", observation)


def payment(observation: str):
    log("perception.payment", observation)


def status(observation: str):
    log("perception.status", observation)


def request(observation: str):
    log("perception.request", observation)


def summary(observation: str):
    log("perception.summary", observation)
