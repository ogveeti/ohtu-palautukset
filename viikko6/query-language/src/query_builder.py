from matchers import All, And, HasAtLeast, HasFewerThan, Not, Or, PlaysIn


class QueryBuilder:
    def __init__(self, *matcher_factories):
        self._matcher_factories = matcher_factories

    def plays_in(self, team):
        return QueryBuilder(*self._matcher_factories, lambda: PlaysIn(team))

    def has_at_least(self, value, attr):
        return QueryBuilder(*self._matcher_factories, lambda: HasAtLeast(value, attr))

    def has_fewer_than(self, value, attr):
        return QueryBuilder(*self._matcher_factories, lambda: HasFewerThan(value, attr))

    def and_not(self, query):
        return QueryBuilder(*self._matcher_factories, lambda: Not(query.build()))

    def one_of(self, *queries):
        def create_matcher():
            return Or(*(query.build() for query in queries))

        return QueryBuilder(*self._matcher_factories, create_matcher)

    def build(self):
        if not self._matcher_factories:
            return All()

        return And(*(create_matcher() for create_matcher in self._matcher_factories))
