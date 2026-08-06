from dataclasses import dataclass
from itertools import combinations

from .models import ActionKind, RoundResult, Interaction
from .scores import GameScorer
from .player import Player


@dataclass
class Round:
    """A single round of the n-way prisoner's dilemma.

    Every player interacts with every other player exactly once. For each
    unordered pair, both players choose an action toward the other, producing
    one :class:`Interaction`. The collected interactions are handed to the
    ``scorer`` (owned by the game) to produce per-player scores for the round.
    """

    players: list[Player]
    scorer: GameScorer

    def play(self) -> RoundResult:
        self._validate_players()
        interactions = [self._interact(a, b) for a, b in combinations(self.players, 2)]
        scores = list(self.scorer.score(interactions))
        return RoundResult(interactions=interactions, scores=scores)

    def _interact(self, a: Player, b: Player) -> Interaction:
        return Interaction(
            a_id=a.id,
            b_id=b.id,
            a_defects=a.act(b.id) == ActionKind.ATTACK,
            b_defects=b.act(a.id) == ActionKind.ATTACK,
        )

    def _validate_players(self) -> None:
        if len(self.players) < 2:
            raise ValueError("a round needs at least two players")
        ids = [p.id for p in self.players]
        if len(set(ids)) != len(ids):
            raise ValueError("player ids must be unique")
