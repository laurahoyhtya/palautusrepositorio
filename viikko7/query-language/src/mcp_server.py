from mcp.server import MCPServer
from statistics import Statistics
from player_reader import PlayerReader
from query_parser import parse

URL = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
stats = Statistics(PlayerReader(URL))

mcp = MCPServer("NHL-tilastot")


@mcp.tool()
def top_scorers(how_many: int) -> list[str]:
    """Return the players with the most points in the NHL 2024-25 season."""
    return [str(player) for player in stats.top_scorers(how_many)]


@mcp.tool()
def team_players(team: str) -> list[str]:
    """Return all players whose team code exactly matches `team`.

    Use this tool to list a team's full roster from the NHL 2024-25 season when
    no statistical filters are requested. For conditions on goals, assists,
    or points, use `query_players` instead. Team codes are case-sensitive, for
    example `NYR` or `EDM`.
    """
    return [str(player) for player in stats.team(team)]


@mcp.tool()
def query_players(query: str) -> list[str]:
    """Return players matching a query-language expression.

    Write conditions joined by lowercase `and` and `or`; `and` has higher
    precedence than `or`. Supported conditions are `team = TEAM`,
    `goals >= INTEGER`, `assists >= INTEGER`, `points >= INTEGER`, and
    `goals < INTEGER`, `assists < INTEGER`, or `points < INTEGER`. Team codes
    and attributes are case-sensitive, and parentheses are not supported.

    Example: `team = NYR and goals >= 10 and goals < 20`.
    """
    return [str(player) for player in stats.matches(parse(query))]


if __name__ == "__main__":
    mcp.run()