class Plus:
    def __init__(self, logiikka):
        self._logiikka = logiikka

    def suorita(self, operandi):
        self._logiikka.aseta_arvo(self._logiikka.arvo() + operandi)

class Miinus:
    def __init__(self, logiikka):
        self._logiikka = logiikka

    def suorita(self, operandi):
        self._logiikka.aseta_arvo(self._logiikka.arvo() - operandi)

class Nollaa:
    def __init__(self, logiikka):
        self._logiikka = logiikka

    def suorita(self, operandi):
        self._logiikka.aseta_arvo(0)

class Sovelluslogiikka:
    def __init__(self, arvo=0):
        self._arvo = arvo
        self.komennot = {
            1: Plus(self),
            2: Miinus(self),
            3: Nollaa(self),
        }

    def hae(self, komento):
        return self.komennot.get(komento)
            
    def aseta_arvo(self, arvo):
        self._arvo = arvo

    def arvo(self):
        return self._arvo
