from enum import Enum, auto
from dataclasses import dataclass


class ActionKind(Enum):
    ATTACK = auto()
    COOOP = auto()


@dataclass
class Interaction:
    a_id: int
    b_id: int
    a_defects: bool
    b_defects: bool


@dataclass
class PlayerScore:
    player_id: int
    score: int


@dataclass
class RoundResult:
    """The recorded outcome of a single round."""

    interactions: list[Interaction]
    scores: list[PlayerScore]
