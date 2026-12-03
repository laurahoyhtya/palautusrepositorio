from abc import ABC, abstractmethod

from tuomari import Tuomari


SIIRTOJEN_NIMET = {
    "k": "Kivi",
    "p": "Paperi",
    "s": "Sakset",
}


class KiviPaperiSakset(ABC):
    toinen_pelaaja_on_ihminen = False

    def __init__(self):
        self._tuomari = Tuomari()

    @property
    def tulos(self):
        return {
            "ekan_pisteet": self._tuomari.ekan_pisteet,
            "tokan_pisteet": self._tuomari.tokan_pisteet,
            "tasapelit": self._tuomari.tasapelit,
        }

    @staticmethod
    def onko_ok_siirto(siirto):
        return siirto in SIIRTOJEN_NIMET

    def pelaa(self):
        self._tuomari = Tuomari()

        while True:
            ekan_siirto = self._ensimmaisen_siirto()
            if not self.onko_ok_siirto(ekan_siirto):
                break

            try:
                _, tokan_siirto = self.pelaa_kierros(ekan_siirto)
            except ValueError:
                break

            self._ilmoita_toisen_siirto(tokan_siirto)
            print(self._tuomari)

        print("Kiitos!")
        print(self._tuomari)

    def pelaa_kierros(self, ekan_siirto, tokan_siirto=None):
        if not self.onko_ok_siirto(ekan_siirto):
            raise ValueError("Siirron pitää olla k, p tai s.")

        if not self.toinen_pelaaja_on_ihminen or tokan_siirto is None:
            tokan_siirto = self._toisen_siirto(ekan_siirto)

        if not self.onko_ok_siirto(tokan_siirto):
            raise ValueError("Siirron pitää olla k, p tai s.")

        self._tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
        return ekan_siirto, tokan_siirto

    def _ensimmaisen_siirto(self):
        return input("Ensimmäisen pelaajan siirto: ")

    @abstractmethod
    def _toisen_siirto(self, ensimmaisen_siirto):
        raise NotImplementedError

    def _ilmoita_toisen_siirto(self, siirto):
        pass
