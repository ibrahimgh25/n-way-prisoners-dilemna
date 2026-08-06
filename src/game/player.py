from typing import Protocol, runtime_checkable

from .models import ActionKind, Interaction, PlayerScore, RoundResult
from .scores import GameScorer


@runtime_checkable
class Player(Protocol):
    """A participant in the game.

    A player is identified by a unique ``id`` and decides how to act toward
    each opponent it is paired with. Returning :data:`ActionKind.ATTACK` means
    the player defects against that opponent this turn.
    """

    id: int

    def act(self, opponent_id: int) -> ActionKind: ...


@runtime_checkable
class ObservingPlayer(Player, Protocol):
    """A :class:`Player` that remembers what happened between rounds.

    After every round the game calls :meth:`observe` with that round's full
    result — so the player can see what *every* other player did (against
    anyone, not just itself) — and the running overall total per player.

    Implementing this is optional: a plain :class:`Player` that ignores history
    simply won't be notified.
    """

    def observe(self, result: RoundResult, totals: list[PlayerScore]) -> None: ...
