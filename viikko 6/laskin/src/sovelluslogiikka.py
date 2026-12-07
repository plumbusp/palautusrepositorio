class Plus:
    def __init__(self, logiikka):
        self._logiikka = logiikka

    def suorita(self, operandi):
        self._logiikka.aseta_arvo(self._logiikka.arvo(), self._logiikka.arvo() + operandi)

class Miinus:
    def __init__(self, logiikka):
        self._logiikka = logiikka

    def suorita(self, operandi):
        self._logiikka.aseta_arvo(self._logiikka.arvo(), self._logiikka.arvo() - operandi)

class Nollaa:
    def __init__(self, logiikka):
        self._logiikka = logiikka

    def suorita(self, operandi):
        self._logiikka.aseta_arvo(self._logiikka.arvo(),0)

class Kumoa:
    def __init__(self, logiikka):
        self._logiikka = logiikka
    def suorita(self, operandi):
        previous_value = self._logiikka.previous_value()
        self._logiikka.aseta_arvo(self._logiikka.arvo(), previous_value)




class Sovelluslogiikka:
    def __init__(self, arvo=0):
        self._arvo = arvo
        self._previous_value = arvo
        self.komennot = {
            1: Plus(self),
            2: Miinus(self),
            3: Nollaa(self),
            4: Kumoa(self),
        }

    def hae(self, komento):
        return self.komennot.get(komento)
            
    def aseta_arvo(self, previous_value, arvo):
        self._previous_value = previous_value
        self._arvo = arvo

    def arvo(self):
        return self._arvo
    def previous_value(self):
        return self._previous_value
