from pelin_tehdas import PELIMUODOT, luo_peli


def main():
    while True:
        print("Valitse pelataanko")
        for tunnus, (nimi, _) in PELIMUODOT.items():
            print(f" ({tunnus}) {nimi}")
        print("Muilla valinnoilla lopetetaan")

        peli = luo_peli(input())

        if peli is None:
            break

        print(
            "Peli loppuu, kun siirto on virheellinen tai toisella pelaajalla on "
            "vähintään kolme voittoa ja kahden voiton johto."
        )
        peli.pelaa()


if __name__ == "__main__":
    main()
