from .signal import LinerSignal
from .target import LinerTarget

from . import auth
from . import users
from . import products
from . import orders
from . import upload
from . import health


class Communication:
    @staticmethod
    def dispatch(signal: LinerSignal):
        match signal.target:

            case LinerTarget.AUTH:
                return auth.observe(signal.packet.observation)

            case LinerTarget.USERS:
                return users.observe(signal.packet.observation)

            case LinerTarget.PRODUCTS:
                return products.observe(signal.packet.observation)

            case LinerTarget.ORDERS:
                return orders.observe(signal.packet.observation)

            case LinerTarget.UPLOAD:
                return upload.observe(signal.packet.observation)

            case LinerTarget.HEALTH:
                return health.observe(signal.packet.observation)

            case _:
                raise ValueError(
                    f"Unknown target: {signal.target}"
                )

    @staticmethod
    def transmit(signal: LinerSignal):
        return Communication.dispatch(signal)
