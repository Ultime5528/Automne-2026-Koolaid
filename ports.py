from ultime.immutable import Immutable

"""
Respect the naming convention : "subsystem" _ "component type" _ "precision"

Put port variables into the right category: CAN - PWM - DIO

Order port numbers, ex:
    shooter_motor = 0
    drivetrain_motor_fr = 1
    drivetrain_motor_rr = 2
"""


class CAN(Immutable):
    arm_motor = 1
    slide_motor = 2
    grabber_motor = 10

class PWM(Immutable):
    drivetrain_motor_back_right = 2
    drivetrain_motor_back_left = 1
    drivetrain_motor_front_right = 3
    drivetrain_motor_front_left = 9
    funnel_servo = 4

class DIO(Immutable):
    arm_switch_up = 9
    arm_switch_down = 7
    grab_switch = 6
    drivetrain_encodor_a = 4
    drivetrain_encoder_b = 5



class PDP(Immutable):
    pass
