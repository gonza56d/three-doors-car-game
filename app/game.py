"""
App's game logic.
"""

from random import randint

from app.models import Game


def play_game(change_door: bool) -> bool:
    """
    Simulate running the game once.

    Params:
        - change_door: bool = Indicate if player decides to change the door (true) or keep the original door (false).
    Returns:
        - bool = Indicate if the player won by returning true or false if they lost.
    """
    new_game = Game()
    new_game.player_chose_door(randint(1, new_game.doors))
    new_game.reveal_door_without_car()
    if change_door:
        new_game.player_change_door()
    return new_game.did_player_win()
