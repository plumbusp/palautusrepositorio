from matchers import And, HasAtLeast, PlaysIn, All, Not, HasFewerThan, Or


class QueryBuilder:
    def __init__(self, matcher=None):
        self._matcher = matcher if matcher is not None else All()

    def plays_in(self, team):
        return QueryBuilder(And(self._matcher, PlaysIn(team)))

    def has_at_least(self, value, attr):
        return QueryBuilder(And(self._matcher, HasAtLeast(value, attr)))

    def has_fewer_than(self, value, attr):
        return QueryBuilder(And(self._matcher, HasFewerThan(value, attr)))
    
    def one_of(self, *queries):
        matchers = []
        for query in queries:
            matcher = query.build()
            matchers.append(matcher)

        return QueryBuilder(And(self._matcher, Or(*matchers)))
    
    def build(self):
        return self._matcher