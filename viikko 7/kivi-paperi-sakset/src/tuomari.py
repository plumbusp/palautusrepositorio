
# Pelaaja tarvitsee kolme voittoa päättääkseen pelin.
WINNING_SCORE = 3
STRIKE_LIMIT = 2


# Luokka pitää kirjaa ensimmäisen ja toisen pelaajan pisteistä sekä tasapelien määrästä.
class Tuomari:
    def __init__(self):
        self.ekan_pisteet = 0
        self.tokan_pisteet = 0
        self.tasapelit = 0
        self.ekan_strike = 0
        self.tokan_strike = 0

    def kirjaa_siirto(self, ekan_siirto, tokan_siirto):
        if self._tasapeli(ekan_siirto, tokan_siirto):
            self.tasapelit = self.tasapelit + 1
        elif self._eka_voittaa(ekan_siirto, tokan_siirto):
            self.ekan_pisteet = self.ekan_pisteet + 1
            self._laske_strike(1)
        else:
            self.tokan_pisteet = self.tokan_pisteet + 1
            self._laske_strike(2)

    def __str__(self):
        return f"Pelitilanne: {self.ekan_pisteet} - {self.tokan_pisteet}\nTasapelit: {self.tasapelit}"

    # sisäinen metodi, jolla tarkastetaan tuliko tasapeli
    def _tasapeli(self, eka, toka):
        if eka == toka:
            return True

        return False

    # sisäinen metodi joka tarkastaa voittaako eka pelaaja tokan
    def _eka_voittaa(self, eka, toka):
        if eka == "k" and toka == "s":
            return True
        elif eka == "s" and toka == "p":
            return True
        elif eka == "p" and toka == "k":
            return True

        return False

    def voittaja(self):
        if self.ekan_pisteet >= WINNING_SCORE and self.ekan_strike >= STRIKE_LIMIT:
            return 1
        if self.tokan_pisteet >= WINNING_SCORE and self.tokan_strike >= STRIKE_LIMIT:
            return 2
        return None

    def _laske_strike(self, win_num):
        if win_num == 1:
            if self.ekan_strike >= 0:
                self.ekan_strike += 1
                self.tokan_strike = 0
        elif win_num == 2:
            if self.tokan_strike >= 0:
                self.tokan_strike += 1
                self.ekan_strike = 0