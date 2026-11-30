class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player_1 = Player(player1_name)
        self.player_2 = Player(player2_name)


    def get_score(self):
        score = ""
        temp_score = 0

        if self.player_1.score() == self.player_2.score():
            if self.player_1.score() == 0:
                score = "Love-All"
            elif self.player_1.score() == 1:
                score = "Fifteen-All"
            elif self.player_1.score() == 2:
                score = "Thirty-All"
            else:
                score = "Deuce"

        elif self.player_1.score() >= 4 or self.player_2.score() >= 4:
            minus_result = self.player_1.score() - self.player_2.score()
            if minus_result == 1:
                score = "Advantage player1"
            elif minus_result == -1:
                score = "Advantage player2"
            elif minus_result >= 2:
                score = "Win for player1"
            else:
                score = "Win for player2"
        else:
            for i in range(1, 3):
                if i == 1:
                    temp_score = self.player_1.score()
                else:
                    score = score + "-"
                    temp_score = self.player_2.score()

                if temp_score == 0:
                    score = score + "Love"
                elif temp_score == 1:
                    score = score + "Fifteen"
                elif temp_score == 2:
                    score = score + "Thirty"
                elif temp_score == 3:
                    score = score + "Forty"

        return score
class Player:
    def __init__(self, name):
        self._name =name
        self._score = 0

    def won_point(self):
        self._score +=1

    def score(self):
        return self._score