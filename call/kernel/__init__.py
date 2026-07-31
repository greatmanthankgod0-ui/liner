from ..packet import Observe, Heartbeat, Log
from ..signal import emit
from ..target import LinerTarget

from . import perception
from . import attention
from . import recollection
from . import understanding
from . import evaluation
from . import reasoning
from . import initial_response


def log(category: str, observation: str):
    emit(
        LinerTarget.KERNEL,
        Log(
            category=category,
            data=observation,
        ),
    )


def observe(observation: str):
    emit(
        LinerTarget.KERNEL,
        Observe(
            observation=observation,
        ),
    )


def heartbeat():
    emit(
        LinerTarget.KERNEL,
        Heartbeat(),
    )
