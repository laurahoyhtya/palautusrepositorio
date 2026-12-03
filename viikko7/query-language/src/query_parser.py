import re

from query_builder import QueryBuilder


_TOKEN_PATTERN = re.compile(r"\s*(>=|=|<|[A-Za-z_][A-Za-z0-9_]*|\d+)")
_NUMERIC_ATTRIBUTES = {"goals", "assists", "points"}


class _QueryParser:
    def __init__(self, query):
        self._tokens = self._tokenize(query)
        self._position = 0

    def parse(self):
        if not self._tokens:
            raise ValueError("Query cannot be empty")

        branches = [self._parse_conjunction()]
        while self._accept("or"):
            branches.append(self._parse_conjunction())

        if self._position != len(self._tokens):
            raise ValueError(f"Unexpected token: {self._current()}")

        queries = [
            self._build_conjunction(branch)
            for branch in branches
        ]
        if len(queries) == 1:
            return queries[0].build()

        return QueryBuilder().one_of(*queries).build()

    def _parse_conjunction(self):
        conditions = [self._parse_condition()]
        while self._accept("and"):
            conditions.append(self._parse_condition())

        return conditions

    def _parse_condition(self):
        attribute = self._take_identifier()
        operator = self._take()

        if attribute == "team":
            if operator != "=":
                raise ValueError("Team conditions must use '='")
            return attribute, operator, self._take_identifier()

        if attribute not in _NUMERIC_ATTRIBUTES:
            raise ValueError(f"Unknown attribute: {attribute}")
        if operator not in (">=", "<"):
            raise ValueError(f"Unsupported operator: {operator}")

        value = self._take()
        if not value.isdigit():
            raise ValueError(f"Expected a number, got: {value}")

        return attribute, operator, int(value)

    @staticmethod
    def _build_conjunction(conditions):
        query = QueryBuilder()
        for attribute, operator, value in conditions:
            if attribute == "team":
                query = query.plays_in(value)
            elif operator == ">=":
                query = query.has_at_least(value, attribute)
            else:
                query = query.has_fewer_than(value, attribute)

        return query

    def _take_identifier(self):
        token = self._take()
        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", token):
            raise ValueError(f"Expected an identifier, got: {token}")
        if token in ("and", "or"):
            raise ValueError(f"Expected an identifier, got: {token}")
        return token

    def _take(self):
        if self._position >= len(self._tokens):
            raise ValueError("Unexpected end of query")

        token = self._tokens[self._position]
        self._position += 1
        return token

    def _current(self):
        if self._position >= len(self._tokens):
            return "end of query"
        return self._tokens[self._position]

    def _accept(self, token):
        if self._position < len(self._tokens) and self._tokens[self._position] == token:
            self._position += 1
            return True
        return False

    @staticmethod
    def _tokenize(query):
        tokens = []
        position = 0
        while position < len(query):
            if query[position:].isspace():
                break

            match = _TOKEN_PATTERN.match(query, position)
            if match is None:
                raise ValueError(f"Invalid query near: {query[position:]!r}")

            tokens.append(match.group(1))
            position = match.end()

        return tokens


def parse(query):
    """Parse a query-language string into a matcher built by QueryBuilder."""
    return _QueryParser(query).parse()
