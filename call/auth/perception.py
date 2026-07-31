from . import log

def login(observation: str):
    log(
        "perception.login",
        observation,
    )

def credentials(observation: str):
    log(
        "perception.credentials",
        observation,
    )

def token(observation: str):
    log(
        "perception.token",
        observation,
    )

def session(observation: str):
    log(
        "perception.session",
        observation,
    )

def permission(observation: str):
    log(
        "perception.permission",
        observation,
    )

def role(observation: str):
    log(
        "perception.role",
        observation,
    )

def request(observation: str):
    log(
        "perception.request",
        observation,
    )

def response(observation: str):
    log(
        "perception.response",
        observation,
    )

def security(observation: str):
    log(
        "perception.security",
        observation,
    )

def summary(observation: str):
    log(
        "perception.summary",
        observation,
    )

