import commands2
from wpilib import PowerDistribution

from subsystems.funnel import Funnel
from commands.arm.maintain import Maintain
from commands.grabber.maintain_grab import MaintainGrab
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
        self.grabber.setDefaultCommand(MaintainGrab(self.grabber))
        self.slider = self.addSubsystem(Slider())
        self.funnel = self.addSubsystem(Funnel())

        self.arm = self.addSubsystem(Arm())
        self.arm.setDefaultCommand(Maintain(self.arm))
        self.pdp = PowerDistribution()

    def addSubsystem[T: Subsystem](self, subsystem: T) -> T:
        self.subsystems.append(subsystem)
        return subsystem
