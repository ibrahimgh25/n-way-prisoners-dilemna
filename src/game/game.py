from collections import defaultdict
from dataclasses import dataclass, field

from .round import Round
from .scores import GameScorer, PlayerScore
from .models import PlayerScore, RoundResult
from .player import ObservingPlayer, Player


@dataclass
class Game:
    """Runs an n-way prisoner's dilemma over a fixed number of rounds.

    The game owns the ``scorer`` and hands it to each round. It records the
    actions and per-round scores of every round, and can aggregate them into an
    overall score per player. Note that the scorer clamps each *round* to its
    min/max; the overall score accumulates those clamped round scores.
    """

    players: list[Player]
    scorer: GameScorer
    num_rounds: int
    rounds: list[RoundResult] = field(default_factory=list)

    def play(self) -> list[RoundResult]:
        """Play every round, recording each round's result.

        After each round, every player that implements
        :class:`ObservingPlayer` is informed of the round's actions and the
        running totals, so strategies can react to history.
        """
        self.rounds = []
        for _ in range(self.num_rounds):
            result = Round(self.players, self.scorer).play()
            self.rounds.append(result)
            self._notify(result)
        return self.rounds

    def _notify(self, result: RoundResult) -> None:
        totals = self.overall_scores()
        for player in self.players:
            if isinstance(player, ObservingPlayer):
                player.observe(result, totals)

    def overall_scores(self) -> list[PlayerScore]:
        """Total score per player across all rounds played so far."""
        totals: dict[int, int] = defaultdict(int)
        for result in self.rounds:
            for player_score in result.scores:
                totals[player_score.player_id] += player_score.score
        return [PlayerScore(pid, score) for pid, score in sorted(totals.items())]
