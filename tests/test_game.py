from app.main import main
from app.models import RunsResults


def test_game_statistics():
    """
    Test that game follow statistics by running 100 times the main funciton with the default amount of games.
    """
    results: list[RunsResults] = []
    for _ in range(100):
        results.append(main())

    assert all([65 <= result.success_rate_when_changing_door <= 67 for result in results])
    assert all([32 <= result.success_rate_when_keeping_door <= 34 for result in results])
