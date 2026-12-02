from ultime.command import Command
from subsystems.funnel import Funnel


class CloseFunnel(Command):
    def __init__(self, funnel:Funnel):
        super().__init__()
        self._funnel = funnel
        self.addRequirements(self._funnel)

    def initialize(self):
        self._funnel.close()

    def isFinished(self) -> bool:
        return True
