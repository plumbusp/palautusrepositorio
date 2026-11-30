class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player_1 = Player(player1_name)
        self.player_2 = Player(player2_name)
        self.love = 0
        self.fifteen = 1
        self.thirty = 2
        self.forty = 3

    


    def get_score(self):
        score = ""
        temp_score = 0

        if self.player_1.score() == self.player_2.score():
            if self.player_1.score() == self.love:
                score = "Love-All"
            elif self.player_1.score() == self.fifteen:
                score = "Fifteen-All"
            elif self.player_1.score() == self.thirty:
                score = "Thirty-All"
            else:
                score = "Deuce"

        elif self.player_1.score() >= 4 or self.player_2.score() >= 4:
            minus_result = self.player_1.score() - self.player_2.score()
            if minus_result == self.fifteen:
                score = "Advantage player1"
            elif minus_result == -self.fifteen:
                score = "Advantage player2"
            elif minus_result >= self.thirty:
                score = "Win for player1"
            else:
                score = "Win for player2"
        else:
            for i in range(1, 3):
                if i == self.fifteen:
                    temp_score = self.player_1.score()
                else:
                    score = score + "-"
                    temp_score = self.player_2.score()

                if temp_score == self.love:
                    score = score + "Love"
                elif temp_score == self.fifteen:
                    score = score + "Fifteen"
                elif temp_score == self.thirty:
                    score = score + "Thirty"
                elif temp_score == self.forty:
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