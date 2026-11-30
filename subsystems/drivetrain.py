
import wpilib

import ports
from ultime.autoproperty import autoproperty
from ultime.subsystem import Subsystem


class Drivetrain(Subsystem):
    # type_precision = autoproperty(valeur_defaut)

    def __init__(self):
        super().__init__()#
        # self._component = wpilib.Component(ports.numero)
        self._encoder = wpilib.Encoder(ports.DIO.drivetrain_encodor_a,ports.DIO.drivetrain_encoder_b)
        self._motor_right = wpilib.PWMSparkMax(ports.PWM.drivetrain_motor_right)
        self._motor_left = wpilib.PWMSparkMax(ports.PWM.drivetrain_motor_left)
        self._motor_left.setInverted(True)


    # def do_something(self):
    #     self._component.set(1.0)
    def logValues(self):
        super().logValues()
        self.log("positions",self.encoder())

    def drive(self, speed):
        self._motor_left.set(speed)
        self._motor_right.set(speed)

    def stop(self):
        self._motor_left.set(0)
        self._motor_right.set(0)

    def getDistance(self):
        return self._encoder.getDistance()

