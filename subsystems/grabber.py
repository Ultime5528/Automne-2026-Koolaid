import rev
import wpilib

import ports
from ultime.subsystem import Subsystem
from ultime.autoproperty import autoproperty

from ultime.subsystem import Subsystem
from ultime.switch import Switch


class Grabber(Subsystem):
    speed_grab = autoproperty(0.1)
    speed_ungrab = autoproperty(-0.5)
    speed_maintain = autoproperty(0.05)

    def __init__(self):
        super().__init__()

        self._motor = self._motor = rev.SparkMax(
            ports.CAN.grabber_motor, rev.SparkMax.MotorType.kBrushless
        )
        self.switch = Switch(Switch.Type.NormallyOpen, ports.DIO.grab_switch)
    def logValues(self):
        super().logValues()
        self.log("have_grabbed", self.have_grabbed())

    def have_grabbed(self):
        return self.switch.isPressed()

    def grab_cylinder(self):
        self._motor.set(self.speed_grab)

    def ungrab_cylinder(self):
        self._motor.set(self.speed_ungrab)

    def maintain_cylinder(self):
        self._motor.set(self.speed_maintain)

    def stop(self):
        self._motor.stopMotor()
