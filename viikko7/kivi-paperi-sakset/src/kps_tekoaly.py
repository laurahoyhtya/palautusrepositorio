from kivi_paperi_sakset import KiviPaperiSakset
from tekoaly import Tekoaly


class KPSTekoaly(KiviPaperiSakset):
    def __init__(self, tekoaly=None):
        super().__init__()
        self._tekoaly = tekoaly if tekoaly is not None else Tekoaly()

    def _toisen_siirto(self, ensimmaisen_siirto):
        tokan_siirto = self._tekoaly.anna_siirto()

        if self.onko_ok_siirto(ensimmaisen_siirto):
            self._tekoaly.aseta_siirto(ensimmaisen_siirto)

        return tokan_siirto

    def _ilmoita_toisen_siirto(self, siirto):
        print(f"Tietokone valitsi: {siirto}")
