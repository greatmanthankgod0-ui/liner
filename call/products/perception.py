from . import log


def product(observation: str):
    log("perception.product", observation)


def sku(observation: str):
    log("perception.sku", observation)


def category(observation: str):
    log("perception.category", observation)


def price(observation: str):
    log("perception.price", observation)


def quantity(observation: str):
    log("perception.quantity", observation)


def inventory(observation: str):
    log("perception.inventory", observation)


def availability(observation: str):
    log("perception.availability", observation)


def seller(observation: str):
    log("perception.seller", observation)


def request(observation: str):
    log("perception.request", observation)


def summary(observation: str):
    log("perception.summary", observation)
