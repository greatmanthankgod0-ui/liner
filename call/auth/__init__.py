from ..packet import LinerPacket
from ..signal import emit
from ..target import LinerTarget


def log(category: str, observation: str):
    emit(
        LinerTarget.AUTH,
        LinerPacket.Log(
            category=category,
            data=observation,
        ),
    )


def observe(observation: str):
    emit(
        LinerTarget.AUTH,
        LinerPacket.Observe(
            observation=observation,
        ),
    )


def heartbeat():
    emit(
        LinerTarget.AUTH,
        LinerPacket.Heartbeat(),
    )


from . import perception
from . import attention
from . import recollection
from . import understanding
from . import evaluation
from . import reasoning
from . import initial_response
