from statistics import Statistics
from player_reader import PlayerReader
from matchers import And, HasAtLeast, Or, PlaysIn
from query_builder import QueryBuilder
from query_parser import parse


def print_matches(title, stats, matcher):
    print(title)
    for player in stats.matches(matcher):
        print(player)
    print()


def main():
    url = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
    reader = PlayerReader(url)
    stats = Statistics(reader)

    matcher = Or(
        HasAtLeast(45, "goals"),
        HasAtLeast(70, "assists")
    )
    print_matches("Vähintään 45 maalia tai 70 syöttöä:", stats, matcher)

    matcher = And(
        HasAtLeast(70, "points"),
        Or(
            PlaysIn("COL"),
            PlaysIn("FLA"),
            PlaysIn("BOS")
        )
    )
    print_matches(
        "Vähintään 70 pistettä joukkueissa COL, FLA tai BOS:",
        stats,
        matcher
    )

    query = QueryBuilder()
    filtered_with_all = stats.matches(query.build())
    print(f"Kaikkien pelaajien määrä: {len(filtered_with_all)}\n")

    matcher = parse("team = NYR and goals >= 10 and goals < 20")
    print_matches("NYR:n merkkijonokysely:", stats, matcher)

    matcher = parse(
        "team = PHI and assists >= 10 and goals < 10 "
        "or team = EDM and points >= 50"
    )
    print_matches(
        "PHI- tai EDM-pelaajat annetuilla piste- ja maaliehdoilla:",
        stats,
        matcher
    )


if __name__ == "__main__":
    main()
