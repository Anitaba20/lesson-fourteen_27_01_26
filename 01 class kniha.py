class Kniha:
    def __init__(self, nazov, autor, isbn, rok_vydania, dostupna=True):
        self.nazov = nazov
        self.autor = autor
        self.isbn = isbn
        self.rok_vydania = rok_vydania
        self.dostupna = dostupna

    def vypozicat(self):
        if self.dostupna:
            self.dostupna = False
            print("Vypožičaná.")
        else:
            print("Kniha už nie je dostupná.")

    def vratit(self):
        self.dostupna = True
        print("Vrátená.")


class Kniznica:
    def __init__(self):
        self.zoznam_knih = []

    def pridaj_knihu(self, kniha):
        self.zoznam_knih.append(kniha)
        print("Kniha pridaná.")

    def vyhladaj_podla_nazvu(self, nazov):
        for kniha in self.zoznam_knih:
            if kniha.nazov == nazov:
                print("Názov:", kniha.nazov)
                print("Autor:", kniha.autor)
                print("ISBN:", kniha.isbn)
                print("Rok vydania:", kniha.rok_vydania)
                print("Dostupná:", kniha.dostupna)
                return
        print("Kniha nebola nájdená.")

    def vypozicaj_podla_isbn(self, isbn):
        for kniha in self.zoznam_knih:
            if kniha.isbn == isbn:
                kniha.vypozicat()
                return
        print("Kniha s daným ISBN neexistuje.")

    def vrat_podla_isbn(self, isbn):
        for kniha in self.zoznam_knih:
            if kniha.isbn == isbn:
                kniha.vratit()
                return
        print("Kniha s daným ISBN neexistuje.")

    def zobraz_dostupne_knihy(self):
        print("Dostupné knihy v knižnici:")
        nasla_sa = False
        for kniha in self.zoznam_knih:
            if kniha.dostupna:
                print("Názov:", kniha.nazov)
                print("Autor:", kniha.autor)
                print()
                nasla_sa = True
        if not nasla_sa:
            print("Žiadne dostupné knihy.")


# --- Hlavný program s menu ---
kniznica = Kniznica()

while True:
    print("\n--- MENU ---")
    print("1 - Pridať knihu")
    print("2 - Vyhľadať knihu podľa názvu")
    print("3 - Vypožičať knihu podľa ISBN")
    print("4 - Vrátiť knihu podľa ISBN")
    print("5 - Zobraziť dostupné knihy")
    print("0 - Ukončiť program")

    volba = input("Vyber možnosť: ")

    if volba == "1":
        nazov = input("Zadaj názov knihy: ")
        autor = input("Zadaj autora: ")
        isbn = input("Zadaj ISBN: ")
        rok = input("Zadaj rok vydania: ")
        kniha = Kniha(nazov, autor, isbn, rok)
        kniznica.pridaj_knihu(kniha)

    elif volba == "2":
        nazov = input("Zadaj názov knihy: ")
        kniznica.vyhladaj_podla_nazvu(nazov)

    elif volba == "3":
        isbn = input("Zadaj ISBN knihy na vypožičanie: ")
        kniznica.vypozicaj_podla_isbn(isbn)

    elif volba == "4":
        isbn = input("Zadaj ISBN knihy na vrátenie: ")
        kniznica.vrat_podla_isbn(isbn)

    elif volba == "5":
        kniznica.zobraz_dostupne_knihy()

    elif volba == "0":
        print("Program ukončený.")
        break

    else:
        print("Neplatná voľba, skús znova.")