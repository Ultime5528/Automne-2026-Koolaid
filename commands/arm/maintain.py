from subsystems.arm import Arm
from ultime.command import Command


class Maintain(Command):
    def __init__(self, arm: Arm):
        super().__init__()
        self._arm = arm
        self.addRequirements(self._arm)

    def initialize(self):
        pass

    def execute(self):
        self._arm.maintain()


    def end(self, interrupted: bool) -> None:
        self._arm.stop()
