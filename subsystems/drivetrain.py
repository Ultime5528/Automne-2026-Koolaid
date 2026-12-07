
import wpilib

import ports
from ultime.subsystem import Subsystem


class Drivetrain(Subsystem):
    # type_precision = autoproperty(valeur_defaut)


    def __init__(self):
        super().__init__()#
        # self._component = wpilib.Component(ports.numero)
        self._encoder = wpilib.Encoder(ports.DIO.drivetrain_encodor_a,ports.DIO.drivetrain_encoder_b)
        self._motor_front_right = wpilib.VictorSP(ports.PWM.drivetrain_motor_front_right)
        self._motor_front_left = wpilib.VictorSP(ports.PWM.drivetrain_motor_front_left)
        self._motor_back_right = wpilib.VictorSP(ports.PWM.drivetrain_motor_back_right)
        self._motor_back_left = wpilib.VictorSP(ports.PWM.drivetrain_motor_back_left)
        
        self._motor_back_left.setInverted(True)
        self._motor_front_left.setInverted(True)

    def logValues(self):
        super().logValues()
        self.log("Distance",self.getDistance())
        self.log("output_front_right",self._motor_front_right.get())
        self.log("output_front_left",self._motor_front_left.get())
        self.log("output_back_right",self._motor_back_right.get())
        self.log("output_back_left",self._motor_back_left.get())

    def drive(self, speed):
        self._motor_front_left.set(speed)
        self._motor_front_right.set(speed)
        self._motor_back_right.set(speed)
        self._motor_back_left.set(speed)

    def stop(self):
        self._motor_back_left.set(0)
        self._motor_front_left.set(0)
        self._motor_back_right.set(0)
        self._motor_front_right.set(0)

    def getDistance(self):
        return self._encoder.getDistance()

