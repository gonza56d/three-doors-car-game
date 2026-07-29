"""
Main module which contains app's only entrypoint.
"""


from app.game import play_game
from app.models import RunsResults


def main(runs: int = 10_000) -> RunsResults:
    """
    Run the game simulations.

    Params:
        - runs: int = The amount of time to simulate each case (changing and keeping door).
    Returns:
        - RunsResults = Object containing information of the results.
    """
    results = RunsResults(runs)
    for _ in range(runs):
        won_changing = play_game(True)
        won_keeping = play_game(False)
        results.success_runs_when_changing_door += (1 if won_changing else 0)
        results.success_runs_when_keeping_door += (1 if won_keeping else 0)
    return results


if __name__ == '__main__':
    main()
