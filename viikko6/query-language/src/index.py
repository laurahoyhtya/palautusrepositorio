from statistics import Statistics
from player_reader import PlayerReader
from matchers import And, HasAtLeast, Or, PlaysIn
from query_builder import QueryBuilder

def main():
    url = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
    reader = PlayerReader(url)
    stats = Statistics(reader)

    print("Vähintään 45 maalia tai 70 syöttöä:")
    matcher = Or(
        HasAtLeast(45, "goals"),
        HasAtLeast(70, "assists")
    )
    for player in stats.matches(matcher):
        print(player)

    print("Vähintään 70 pistettä joukkueissa COL, FLA tai BOS:")
    matcher = And(
        HasAtLeast(70, "points"),
        Or(
            PlaysIn("COL"),
            PlaysIn("FLA"),
            PlaysIn("BOS")
        )
    )
    for player in stats.matches(matcher):
        print(player)

    query = QueryBuilder()
    filtered_with_all = stats.matches(query.build())
    print(len(filtered_with_all))

    query = QueryBuilder()
    matcher = (
        query
        .plays_in("NYR")
        .has_at_least(10, "goals")
        .has_fewer_than(20, "goals")
        .build()
    )
    for player in stats.matches(matcher):
        print(player)

    print("PHI- tai EDM-pelaajat annetuilla piste- ja maaliehdoilla:")
    query = QueryBuilder()
    matcher = (
        query
        .one_of(
            query.plays_in("PHI")
                .has_at_least(10, "assists")
                .has_fewer_than(10, "goals"),
            query.plays_in("EDM")
                .has_at_least(50, "points")
        )
        .build()
    )
    for player in stats.matches(matcher):
        print(player)


if __name__ == "__main__":
    main()
