class All:
    def test(self, player):
        return True

class All:
    def test(self, player):
        return True


class Not:
    def __init__(self, matcher):
        self._matcher = matcher

    def test(self, player):
        return not self._matcher.test(player)

class Or:
    def __init__(self, *matchers):
        self._matchers = matchers

    def test(self, player):
        i = 0
        for matcher in self._matchers:
            if matcher.test(player):
                i+= 1
        if i != 0:
            return True
        else:
            False
                
            

    

class HasFewerThan:
    def __init__(self, value, field_name):
        self._value = value
        self._field_name = field_name

    def test(self, player):
        player_value = getattr(player, self._field_name)

        return player_value < self._value

class And:
    def __init__(self, *matchers):
        self._matchers = matchers

    def test(self, player):
        for matcher in self._matchers:
            if not matcher.test(player):
                return False

        return True

class PlaysIn:
    def __init__(self, team):
        self._team = team

    def test(self, player):
        return player.team == self._team


class HasAtLeast:
    def __init__(self, value, attr):
        self._value = value
        self._attr = attr

    def test(self, player):
        player_value = getattr(player, self._attr)

        return player_value >= self._value
