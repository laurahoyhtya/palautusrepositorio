from enum import Enum
from tkinter import ttk, constants, StringVar


class Komento(Enum):
    SUMMA = 1
    EROTUS = 2
    NOLLAUS = 3


class SummaKomento:
    def __init__(self, sovelluslogiikka, arvo):
        self._sovelluslogiikka = sovelluslogiikka
        self._arvo = arvo

    def suorita(self):
        self._vanha_arvo = self._sovelluslogiikka.arvo()
        self._sovelluslogiikka.plus(self._arvo)

    def kumoa(self):
        self._sovelluslogiikka.aseta_arvo(self._vanha_arvo)


class ErotusKomento:
    def __init__(self, sovelluslogiikka, arvo):
        self._sovelluslogiikka = sovelluslogiikka
        self._arvo = arvo

    def suorita(self):
        self._vanha_arvo = self._sovelluslogiikka.arvo()
        self._sovelluslogiikka.miinus(self._arvo)

    def kumoa(self):
        self._sovelluslogiikka.aseta_arvo(self._vanha_arvo)


class NollausKomento:
    def __init__(self, sovelluslogiikka):
        self._sovelluslogiikka = sovelluslogiikka

    def suorita(self):
        self._vanha_arvo = self._sovelluslogiikka.arvo()
        self._sovelluslogiikka.nollaa()

    def kumoa(self):
        self._sovelluslogiikka.aseta_arvo(self._vanha_arvo)


class KomentoTehdas:
    def __init__(self, sovelluslogiikka):
        self._sovelluslogiikka = sovelluslogiikka

    def luo_komento(self, komento, arvo):
        komennot = {
            Komento.SUMMA: lambda: SummaKomento(self._sovelluslogiikka, arvo),
            Komento.EROTUS: lambda: ErotusKomento(self._sovelluslogiikka, arvo),
            Komento.NOLLAUS: lambda: NollausKomento(self._sovelluslogiikka),
        }
        return komennot[komento]()


class Kayttoliittyma:
    def __init__(self, sovelluslogiikka, root):
        self._sovelluslogiikka = sovelluslogiikka
        self._komento_tehdas = KomentoTehdas(sovelluslogiikka)
        self._komennot = []
        self._root = root

    def kaynnista(self):
        self._arvo_var = StringVar()
        self._arvo_var.set(self._sovelluslogiikka.arvo())
        self._syote_kentta = ttk.Entry(master=self._root)

        tulos_teksti = ttk.Label(textvariable=self._arvo_var)

        summa_painike = ttk.Button(
            master=self._root,
            text="Summa",
            command=lambda: self._suorita_komento(Komento.SUMMA)
        )

        erotus_painike = ttk.Button(
            master=self._root,
            text="Erotus",
            command=lambda: self._suorita_komento(Komento.EROTUS)
        )

        self._nollaus_painike = ttk.Button(
            master=self._root,
            text="Nollaus",
            state=constants.DISABLED,
            command=lambda: self._suorita_komento(Komento.NOLLAUS)
        )

        self._kumoa_painike = ttk.Button(
            master=self._root,
            text="Kumoa",
            state=constants.DISABLED,
            command=self._kumoa
        )

        tulos_teksti.grid(columnspan=4)
        self._syote_kentta.grid(columnspan=4, sticky=(constants.E, constants.W))
        summa_painike.grid(row=2, column=0)
        erotus_painike.grid(row=2, column=1)
        self._nollaus_painike.grid(row=2, column=2)
        self._kumoa_painike.grid(row=2, column=3)

    def _suorita_komento(self, komento):
        arvo = 0

        try:
            arvo = int(self._syote_kentta.get())
        except Exception:
            pass

        suoritettava_komento = self._komento_tehdas.luo_komento(komento, arvo)
        suoritettava_komento.suorita()
        self._komennot.append(suoritettava_komento)
        self._kumoa_painike["state"] = constants.NORMAL

        self._paivita_naytto()
        self._syote_kentta.delete(0, constants.END)

    def _kumoa(self):
        self._komennot[-1].kumoa()
        self._komennot.pop()
        if self._komennot:
            self._kumoa_painike["state"] = constants.NORMAL
        else:
            self._kumoa_painike["state"] = constants.DISABLED
        self._paivita_naytto()

    def _paivita_naytto(self):
        if self._sovelluslogiikka.arvo() == 0:
            self._nollaus_painike["state"] = constants.DISABLED
        else:
            self._nollaus_painike["state"] = constants.NORMAL

        self._arvo_var.set(self._sovelluslogiikka.arvo())
