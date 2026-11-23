import rev
import wpilib
from rev import SparkMaxConfig, SparkBaseConfig, ResetMode, PersistMode

import ports
from ultime.autoproperty import autoproperty
from ultime.subsystem import Subsystem


class Drivetrain(Subsystem):
    # type_precision = autoproperty(valeur_defaut)

    def __init__(self):
        super().__init__()#
        # self._component = wpilib.Component(ports.numero)
        self._encoder = wpilib.Encoder(ports.DIO.drivetrain_encodor_a,ports.DIO.drivetrain_encodor_b)
        self._motor_right = wpilib.PWMSparkMax(ports.PWM.drivetrain_motor_right)
        self._motor_left = wpilib.PWMSparkMax(ports.PWM.drivetrain_motor_left)
        self._motor_left.setInverted(True)


    # def do_something(self):
    #     self._component.set(1.0)
    def drive(self:
        self.motor_left.set(0.8)
        self.motor_right.set(0.8)

    def stop(self):
        self._motor_left.set(0)
        self._motor_right.set(0)

    def getDistance(self):
        return self._encoder.getDistance()