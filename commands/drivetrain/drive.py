from commands2.button import CommandXboxController

from subsystems.drivetrain import Drivetrain
from subsystems.grabber import Grabber
from ultime.command import Command

class Drive(Command):
    def __init__(self, drivetrain: Drivetrain, controller: CommandXboxController) -> None:
        super().__init__()
        self._drivetrain = drivetrain
        self._controller = controller
        self.addRequirements(self._drivetrain)

    def execute(self):
        self._drivetrain.drive(-0.3*self._controller.getLeftY())

    def isFinished(self) -> bool:
        return False

    def end(self, interrupted: bool) -> None:
        self._drivetrain.stop()

