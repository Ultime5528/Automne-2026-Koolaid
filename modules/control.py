from commands.funnel.open import OpenFunnel
from modules.hardware import HardwareModule
from ultime.module import Module


class ControlModule(Module):
    def __init__(
        self,
        hardware: HardwareModule,

    ):
        super().__init__()

        hardware.controller.button(6).onTrue(OpenFunnel(hardware.funnel))

        # """
        # Pilot's buttons
        # """
        # hardware.controller.povLeft().whileTrue(DriveRelative.left(hardware.drivetrain))
        # hardware.controller.povRight().whileTrue(
        #     DriveRelative.right(hardware.drivetrain)
        # )
        # hardware.controller.povUp().whileTrue(
        #     DriveRelative.forwards(hardware.drivetrain)
        # )
        # hardware.controller.povDown().whileTrue(
        #     DriveRelative.backwards(hardware.drivetrain)
        # )
        #
        # """
        # Copilot's panel
        # """
        #
        # # Intake
        # hardware.panel_1.povLeft().onTrue(MovePivot.toDown(hardware.pivot))
        #
        # hardware.panel_1.povRight().onTrue(MovePivot.toUp(hardware.pivot))
        #
        # hardware.panel_1.povUp().onTrue(GrabFuel(hardware.feeder))
        #
        # # Shooter
        # hardware.panel_1.povDown().onTrue(Shoot(hardware.shooter, shooter_calc_module))
        #
        # # Climber
        # hardware.panel_1.button(6).onTrue(MoveClimber.toReady(hardware.climber))
        #
        # hardware.panel_1.button(4).onTrue(
        #     HugAndClimb(hardware.climber, hardware.hugger)
        # )
        #
        # hardware.panel_1.button(3).onTrue(
        #     RetractAndUnhug(hardware.climber, hardware.hugger)
        # )
        #
        # hardware.panel_2.button(5).onTrue(ResetClimber.down(hardware.climber))
        #
        # # ResetGyro
        #
        # hardware.panel_1.button(2).onTrue(
        #     ResetGyro(hardware.drivetrain)
        # )
        #
        # # ResetAll
        #
        # hardware.panel_1.button(1).onTrue(ResetAll(hardware.climber, hardware.hugger, hardware.pivot, hardware.guide))
        #
