from kivi_paperi_sakset import KiviPaperiSakset
from tekoaly import Tekoaly


class KPSTekoaly(KiviPaperiSakset):
    def __init__(self, tekoaly=None):
        self._tekoaly = tekoaly if tekoaly is not None else Tekoaly()

    def _toisen_siirto(self, ensimmaisen_siirto):
        tokan_siirto = self._tekoaly.anna_siirto()
        print(f"Tietokone valitsi: {tokan_siirto}")

        if self._onko_ok_siirto(ensimmaisen_siirto):
            self._tekoaly.aseta_siirto(ensimmaisen_siirto)

        return tokan_siirto
