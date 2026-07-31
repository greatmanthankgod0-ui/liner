class LinerSignal:
    def __init__(self, target, packet):
        self.target = target
        self.packet = packet


def emit(target, packet):
    return LinerSignal(target, packet)
