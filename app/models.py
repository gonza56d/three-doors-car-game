"""
App's object models for representing different entities helping functions' typing.
"""


class RunsResults:

    def __init__(self, runs: int):
        if runs <= 0:
            raise ValueError("Can't run the game zero or less times.")
        self.runs = runs
        self.success_runs_when_keeping_door: int = 0
        self.success_runs_when_changing_door: int = 0

    @property
    def success_rate_when_keeping_door(self) -> int:
        return self.success_runs_when_keeping_door * 100 // self.runs

    @property
    def success_rate_when_changing_door(self) -> int:
        return self.success_runs_when_changing_door * 100 // self.runs
