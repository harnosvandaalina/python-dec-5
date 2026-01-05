# Név/Évfolyam/Átlag
class Diak:
    def __init__(self, nev: str, evfolyam: str, atlag: str):
        self.nev = nev
        self.evfolyam = int(evfolyam)
        self.atlag = float(atlag.replace(",","."))