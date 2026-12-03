from kps_parempi_tekoaly import KPSParempiTekoaly
from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja
from kps_tekoaly import KPSTekoaly


PELIMUODOT = {
    "a": ("Ihmistä vastaan", KPSPelaajaVsPelaaja),
    "b": ("Tekoälyä vastaan", KPSTekoaly),
    "c": ("Parannettua tekoälyä vastaan", KPSParempiTekoaly),
}


def luo_peli(valinta):
    for tunnus, (_, pelin_luokka) in PELIMUODOT.items():
        if valinta.endswith(tunnus):
            return pelin_luokka()

    return None
