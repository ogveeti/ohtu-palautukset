import re

from query_builder import QueryBuilder


_TEAM_CONDITION = re.compile(r"team\s*=\s*([A-Z]{3})")
_NUMERIC_CONDITION = re.compile(r"([^\s<>=]+)\s*(>=|<)\s*([+-]?[0-9]+)")
_NOT_PREFIX = re.compile(r"not\b\s*")


def _add_condition(builder, condition):
    team = _TEAM_CONDITION.fullmatch(condition)
    if team:
        return builder.plays_in(team[1])

    numeric = _NUMERIC_CONDITION.fullmatch(condition)
    if numeric and numeric[1].isidentifier():
        attribute, operator, value = numeric.groups()
        if operator == ">=":
            return builder.has_at_least(int(value), attribute)
        return builder.has_fewer_than(int(value), attribute)

    raise ValueError(f"Invalid condition: {condition!r}")


def _parse_and_group(group):
    builder = QueryBuilder()
    for condition in re.split(r"\band\b", group):
        condition = condition.strip()
        negated = False
        while prefix := _NOT_PREFIX.match(condition):
            condition = condition[prefix.end():]
            negated = not negated

        if negated:
            builder = builder.and_not(_add_condition(QueryBuilder(), condition))
        else:
            builder = _add_condition(builder, condition)
    return builder


def parse(query: str):
    """Build a player matcher from a query string."""
    groups = [_parse_and_group(group) for group in re.split(r"\bor\b", query)]
    if len(groups) == 1:
        return groups[0].build()
    return QueryBuilder().one_of(*groups).build()
