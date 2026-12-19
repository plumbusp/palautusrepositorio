from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja
from kps_tekoaly import KPSTekoaly
from tekoaly import Tekoaly
from tekoaly_parannettu import TekoalyParannettu

class KVPFactory:
    _pelit = {"a": lambda: KPSPelaajaVsPelaaja(),
               "b": lambda: KPSTekoaly(Tekoaly()), 
               "c": lambda: KPSTekoaly(TekoalyParannettu(10))}
    @staticmethod
    def hae(vastaus:str):
        peli = KVPFactory._pelit.get(vastaus.strip()[-1:])
        if peli == None:
            return None
        peli = peli()
        return peli

        

def main():
    while True:
        print("Valitse pelataanko"
              "\n (a) Ihmistä vastaan"
              "\n (b) Tekoälyä vastaan"
              "\n (c) Parannettua tekoälyä vastaan"
              "\nMuilla valinnoilla lopetetaan"
              )

        vastaus = input()
        peli = KVPFactory.hae(vastaus)
        if peli == None:
            break

        print(
            "Peli loppuu kun pelaaja antaa virheellisen siirron eli jonkun muun kuin k, p tai s"
        )

        peli.pelaa()


if __name__ == "__main__":
    main()
