"""
App's object models for representing different entities helping functions' typing.
"""

from random import randint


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


class Game:

    def __init__(self):
        self.door_with_car: int = randint(1, 3)
        self.player_door: int | None = None
        self.player_did_change_door: bool = False
        self.revealed_door_without_car: int | None = None

    @property
    def doors(self) -> int:
        """Amount of doors in the game."""
        return 3

    def player_chose_door(self, door_number: int) -> None:
        if 1 > door_number > self.doors:
            raise ValueError(f'Cannot chose a door number less than 1 or more than {self.doors}.')
        self.player_door = door_number

    def player_change_door(self) -> None:
        if self.revealed_door_without_car is None:
            raise ValueError("Cannot change player's door before presentator reveals door without car.")

        for door in range(1, self.doors + 1):
            if door != self.player_door and door != self.revealed_door_without_car:
                self.player_door = door
                break
        else:
            raise ValueError(
                "Illegal state: There was no door different from player's previous chose and revealed one."
            )
        self.player_did_change_door = True

    def reveal_door_without_car(self) -> None:
        """
        Reveal which door from the one that the player didn't pick doens't have the car,
        assigning that value to `self.revealed_door_without_car`.
        """
        if self.revealed_door_without_car:
            raise ValueError("Illegal state: Cannot reveal the door more than once.")
        for door in range(1, self.doors + 1):
            if door != self.player_door and door != self.door_with_car:
                self.revealed_door_without_car = door
                return
        raise ValueError("Illegal state: There was no door which was not the player's door nor the door with the car.")

    def did_player_win(self) -> bool:
        if self.player_door is None:
            raise ValueError("Illegal state: Cannot determine if player won when they didn't pick a door yet.")
        if not self.revealed_door_without_car:
            raise ValueError(
                "Illegal state: Cannot determine if player won when the presentator didn't reveal empty door yet."
            )
        return self.player_door == self.door_with_car

