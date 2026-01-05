from Diak import Diak

def sorokba() ->list[str]:
    f = open("suli.txt", "r", encoding="utf8")
    f.readline()
    # listát készít
    sorok = f.readlines()
    f.close()
    return sorok


def objektum_listaba(sorok: list[str]) -> list[Diak]:
    diakok = []
    for i in range(len(sorok)):
        adatok_tiszta = sorok[i].strip()
        a_kesz = adatok_tiszta.split("/")
        # objektum az osztály alapján
        diak = Diak(a_kesz[0], a_kesz[1], a_kesz[2])
        diakok.append(diak)
    return diakok


def suli_atlag(diakok: list[Diak]):
    osszeg = 0
    hossz = len(diakok)
    for i in range(hossz):
        osszeg += diakok[i].atlag
    return osszeg/hossz


def legnagyobb_diak(diakok: list[Diak]) -> str:
    max_index = 0
    for i in range(1, len(diakok)):
        if diakok[i].atlag > diakok[max_index].atlag:
            max_index = i
    return diakok[max_index].nev


def osztalyok(diakok: list[Diak], evfolyam: int) -> int:
    db = 0
    for i in range(len(diakok)):
        if diakok[i].evfolyam == evfolyam:
            db += 1
    return db

def atlag_db(diakok: list[Diak], atlag: float):
    db = 0
    for i in range(len(diakok)):
        if diakok[i].atlag > atlag:
            db += 1
    return db

def abc_nev(diakok: list[Diak]) -> str:
    max_index = 0
    for i in range(1, len(diakok)):
        if diakok[i].nev < diakok[max_index].nev:
            max_index = i
    return diakok[max_index].nev

def teljes():
    sorok = sorokba()
    diakok = objektum_listaba(sorok)
    print(f"Ennyi adatsora van: {len(diakok)}.")
    # print(diakok[2].atlag)
    print(f"A suli átlag: {suli_atlag(diakok):.2f}.")
    print(f"A legnagyobb átlagú diák neve: {legnagyobb_diak(diakok)}.")
    print(f"Az elsősök száma: {osztalyok(diakok,1)} db.")
    # print(f"A suli átlag: {round(suli_atlag(diakok), 2)}.")
    atlag = 4
    szazalek = atlag_db(diakok, atlag)/len(diakok)
    print(f"a {atlag} fölötti diákok százaléka {szazalek:.2%}")
    print(f"Az abc ben előrébb lévő {abc_nev(diakok)}")

