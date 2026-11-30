POINT_NAMES = ("Love", "Fifteen", "Thirty", "Forty")
DEUCE_POINTS = 3
MINIMUM_WINNING_POINTS = 4
WINNING_MARGIN = 2

PLAYER_ONE = "player1"
PLAYER_TWO = "player2"


class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self._player1_points = 0
        self._player2_points = 0

    def won_point(self, player_name):
        if player_name == PLAYER_ONE:
            self._player1_points += 1
        else:
            self._player2_points += 1

    def get_score(self):
        if self._player1_points == self._player2_points:
            return self._tied_score()

        leading_points = max(self._player1_points, self._player2_points)
        if leading_points >= MINIMUM_WINNING_POINTS:
            return self._advantage_or_win_score()

        return self._regular_score()

    def _tied_score(self):
        if self._player1_points >= DEUCE_POINTS:
            return "Deuce"

        return f"{POINT_NAMES[self._player1_points]}-All"

    def _advantage_or_win_score(self):
        point_difference = self._player1_points - self._player2_points
        if point_difference > 0:
            leading_player = PLAYER_ONE
        else:
            leading_player = PLAYER_TWO

        if abs(point_difference) >= WINNING_MARGIN:
            return f"Win for {leading_player}"

        return f"Advantage {leading_player}"

    def _regular_score(self):
        player1_score = POINT_NAMES[self._player1_points]
        player2_score = POINT_NAMES[self._player2_points]
        return f"{player1_score}-{player2_score}"
