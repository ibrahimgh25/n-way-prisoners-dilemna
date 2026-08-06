from collections.abc import Generator

from .models import Interaction, PlayerScore


class GameScorer:
    """Rules:
    - A attacks B, B cooperates: B loses 2 points A gains 2 point
    - A attacks B & B attacks A: B & A loses 2 points
    - A cooperates with B and B cooperate with A: A & B get 1 point
    - Maximum loss per round: 6
    - Maximum win per round: 6
    - Every player must interact with every other players
    """

    def __init__(
        self,
        lose_amount: int = -2,
        win_amount=2,
        coop_amount=1,
        min_score=-6,
        max_score: int = 6,
    ):
        self.lose_amount = lose_amount
        self.win_amount = win_amount
        self.coop_amount = coop_amount
        self.min_score = min_score
        self.max_score = max_score

    @property
    def num_players(self):
        return len(self.player_ids)

    def score(self, interactions: list[Interaction]) -> list[PlayerScore]:
        scores = []
        for interaction in interactions:
            a_score, b_score = self._score_interaction(
                interaction.a_defects, interaction.b_defects
            )
            scores += [
                PlayerScore(interaction.a_id, a_score),
                PlayerScore(interaction.b_id, b_score),
            ]
        return self.aggregate_scores(scores)

    def _score_interaction(self, a_defects: bool, b_defects: bool):
        if a_defects and b_defects:
            return self.lose_amount, self.lose_amount
        elif a_defects:
            return self.win_amount, self.lose_amount
        elif b_defects:
            return self.lose_amount, self.win_amount
        else:
            return self.win_amount // 2, self.win_amount // 2

    def aggregate_scores(self, scores: list[PlayerScore]) -> Generator[PlayerScore]:
        player_ids = set(score.player_id for score in scores)
        for player_id in player_ids:
            player_scores = [score for score in scores if score.player_id == player_id]
            yield self._sum_player_scores(player_scores)

    def _sum_player_scores(self, scores: list[PlayerScore]) -> PlayerScore:
        total = max(min(sum(s.score for s in scores), self.max_score), self.min_score)
        return PlayerScore(scores[0].player_id, total)
