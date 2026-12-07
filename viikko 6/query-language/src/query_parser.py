import re

from query_builder import QueryBuilder


_TOKEN_PATTERN = re.compile(r"\s*(>=|=|<|[A-Za-z_][A-Za-z0-9_-]*|\d+)")
_ATTRIBUTES = {"assists", "goals", "points"}


def parse(query):
    if not isinstance(query, str):
        raise ValueError("Query must be a string")

    tokens = []
    position = 0
    while position < len(query):
        if query[position:].isspace():
            break

        match = _TOKEN_PATTERN.match(query, position)
        if match is None:
            raise ValueError(f"Invalid query near {query[position:]!r}")

        tokens.append(match.group(1))
        position = match.end()

    parser = _QueryParser(tokens)
    matcher = parser.parse_or()
    if parser.has_more_tokens():
        raise ValueError(f"Unexpected token {parser.peek()!r}")

    return matcher.build()


class _QueryParser:
    def __init__(self, tokens):
        self._tokens = tokens
        self._position = 0

    def parse_or(self):
        queries = [self._parse_and()]
        while self._accept("or"):
            queries.append(self._parse_and())

        if len(queries) == 1:
            return queries[0]

        return QueryBuilder().one_of(*queries)

    def _parse_and(self):
        query = QueryBuilder()
        query = self._add_condition(query)

        while self._accept("and"):
            query = self._add_condition(query)

        return query

    def _add_condition(self, query):
        if not self.has_more_tokens():
            raise ValueError("Expected a query condition")

        attribute = self._consume()
        operator = self._consume()
        value = self._consume()

        if attribute == "team" and operator == "=" and self._is_identifier(value):
            return query.plays_in(value)

        if attribute in _ATTRIBUTES and operator == ">=" and value.isdigit():
            return query.has_at_least(int(value), attribute)

        if attribute in _ATTRIBUTES and operator == "<" and value.isdigit():
            return query.has_fewer_than(int(value), attribute)

        raise ValueError(
            f"Unsupported condition: {attribute} {operator} {value}"
        )

    def _accept(self, token):
        if self.peek() == token:
            self._position += 1
            return True

        return False

    def _consume(self):
        if not self.has_more_tokens():
            raise ValueError("Unexpected end of query")

        token = self._tokens[self._position]
        self._position += 1
        return token

    def has_more_tokens(self):
        return self._position < len(self._tokens)

    def peek(self):
        if not self.has_more_tokens():
            return None

        return self._tokens[self._position]

    @staticmethod
    def _is_identifier(value):
        return re.fullmatch(r"[A-Za-z_][A-Za-z0-9_-]*", value) is not None
