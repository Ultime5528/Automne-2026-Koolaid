import commands2
from wpilib import PowerDistribution




from subsystems.grabber import Grabber
from subsystems.arm import Arm
from subsystems.slider import Slider
from ultime.module import Module
from ultime.subsystem import Subsystem


class HardwareModule(Module):
    def __init__(self):
        super().__init__()
        self.subsystems: list[Subsystem] = []

        self.controller = commands2.button.CommandXboxController(0)
        self.panel_1 = commands2.button.CommandJoystick(1)
        self.panel_2 = commands2.button.CommandJoystick(2)



        self.grabber = self.addSubsystem(Grabber())
        self.arm = self.addSubsystem(Arm())
        self.slider = self.addSubsystem(Slider())



        self.pdp = PowerDistribution()

    def addSubsystem[T: Subsystem](self, subsystem: T) -> T:
        self.subsystems.append(subsystem)
        return subsystem
