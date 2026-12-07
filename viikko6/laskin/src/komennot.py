from abc import ABC, abstractmethod
from enum import Enum


class Komento(Enum):
    SUMMA = 1
    EROTUS = 2
    NOLLAUS = 3


class Laskukomento(ABC):
    def __init__(self, sovelluslogiikka):
        self._sovelluslogiikka = sovelluslogiikka

    def suorita(self):
        self._edellinen_arvo = self._sovelluslogiikka.arvo()
        self._laske()

    def kumoa(self):
        self._sovelluslogiikka.aseta_arvo(self._edellinen_arvo)

    @abstractmethod
    def _laske(self):
        pass


class Summa(Laskukomento):
    def __init__(self, sovelluslogiikka, lue_syote):
        super().__init__(sovelluslogiikka)
        self._lue_syote = lue_syote

    def _laske(self):
        self._sovelluslogiikka.plus(self._lue_syote())


class Erotus(Laskukomento):
    def __init__(self, sovelluslogiikka, lue_syote):
        super().__init__(sovelluslogiikka)
        self._lue_syote = lue_syote

    def _laske(self):
        self._sovelluslogiikka.miinus(self._lue_syote())


class Nollaus(Laskukomento):
    def _laske(self):
        self._sovelluslogiikka.nollaa()


class Komentotehdas:
    def __init__(self, sovelluslogiikka, lue_syote):
        self._komennot = {
            Komento.SUMMA: Summa(sovelluslogiikka, lue_syote),
            Komento.EROTUS: Erotus(sovelluslogiikka, lue_syote),
            Komento.NOLLAUS: Nollaus(sovelluslogiikka),
        }

    def hae(self, komento):
        return self._komennot[komento]
