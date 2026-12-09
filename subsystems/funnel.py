import wpilib
from ultime.autoproperty import autoproperty
import ports

from ultime.subsystem import Subsystem


class Funnel(Subsystem):

    angle_close = autoproperty(180.0)
    angle_open = autoproperty(0.0)

    def __init__(self):
        super().__init__()
        self._servo = wpilib.Servo(ports.PWM.funnel_servo)

    def logValues(self):
        super().logValues()
        self.log("position", self.get_angle())

    def open(self):
        self._servo.setAngle(self.angle_open)

    def get_angle(self):
        return self._servo.getAngle()

    def close(self):
        self._servo.setAngle(self.angle_close)