from subsystems.slider import Slider
from ultime.command import Command


class SlideRight(Command):

    def __init__(self, slider: Slider):
        super().__init__()
        self._slider = slider
        self.addRequirements(self._slider)

    def initialize(self):
        pass

    def execute(self):
        self._slider.slide_right()

    def end(self, interrupted: bool) -> None:
        self._slider.stop()
