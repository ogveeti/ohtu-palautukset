from tkinter import ttk, constants, StringVar

from komennot import Komento, Komentotehdas


class Kayttoliittyma:
    def __init__(self, sovelluslogiikka, root):
        self._sovelluslogiikka = sovelluslogiikka
        self._root = root
        self._komennot = Komentotehdas(sovelluslogiikka, self._lue_syote)
        self._edellinen_komento = None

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

    def _lue_syote(self):
        try:
            return int(self._syote_kentta.get())
        except ValueError:
            return 0

    def _suorita_komento(self, komento):
        komento_olio = self._komennot.hae(komento)
        komento_olio.suorita()
        self._edellinen_komento = komento_olio
        self._paivita_naytto()

    def _kumoa(self):
        if self._edellinen_komento is None:
            return

        self._edellinen_komento.kumoa()
        self._edellinen_komento = None
        self._paivita_naytto()

    def _paivita_naytto(self):
        arvo = self._sovelluslogiikka.arvo()
        self._nollaus_painike["state"] = (
            constants.DISABLED if arvo == 0 else constants.NORMAL
        )
        self._kumoa_painike["state"] = (
            constants.DISABLED if self._edellinen_komento is None else constants.NORMAL
        )
        self._syote_kentta.delete(0, constants.END)
        self._arvo_var.set(arvo)
