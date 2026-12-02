from subsystems.slider import Slider
from ultime.command import Command


class SlideLeft(Command):

    def __init__(self, slider: Slider):
        super().__init__()
        self.slider = slider
        self.addRequirements(self.slider)

    def initialize(self):
        pass

    def execute(self):
        self.slider.slide_left()

    def end(self, interrupted: bool) -> None:

        self.slider.stop()

