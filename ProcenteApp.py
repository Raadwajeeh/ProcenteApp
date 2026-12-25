"""Procente App: los acht soorten procentsommen op en toon de berekening."""

MENU = """Welk type procentsom wil je oplossen; maak je keuze:
[1] Hoeveel is x% van y?
[2] Hoeveel % is x van y?
[3] x neemt toe met y%; hoeveel heb je nu?
[4] x neemt af met y%; hoeveel heb je nu?
[5] x neemt toe van oud → nieuw; met hoeveel %?
[6] x neemt af van oud → nieuw; met hoeveel %?
[7] Terugrekenen na toename (nieuw bekend, oud onbekend)
[8] Terugrekenen na afname (nieuw bekend, oud onbekend)
[0] Stoppen"""


def vraag_getal(vraag):
    """Vraag net zo lang door tot de gebruiker een geldig getal invoert."""
    while True:
        try:
            return float(input(vraag).replace(",", "."))
        except ValueError:
            print("Voer een geldig getal in.")


def toon(vraag, antwoord, berekening):
    print(f"De vraag is: {vraag}")
    print(f"Het antwoord is: {antwoord}")
    print(f"De berekening is: {berekening}")


def percentage_van():
    x = vraag_getal("Wat is x (% getal)? ")
    y = vraag_getal("Wat is y (basis)? ")
    antwoord = x / 100 * y
    toon(f"hoeveel is {x:g}% van {y:g}?", f"{antwoord:.2f}",
         f"{x:g}% = {x / 100:g} en {x / 100:g} x {y:g} = {antwoord:.2f}")


def hoeveel_procent():
    x = vraag_getal("Wat is x? ")
    y = vraag_getal("Wat is y? ")
    if y == 0:
        print("Let op: je kunt niet delen door 0.")
        return
    antwoord = x / y * 100
    toon(f"hoeveel % is {x:g} van {y:g}?", f"{antwoord:.2f}%",
         f"{x:g} : {y:g} = {x / y:.4f}; {x / y:.4f} x 100 = {antwoord:.2f}%")


def nieuwe_waarde(toename):
    woord, teken, richting = ("toe", "+", 1) if toename else ("af", "-", -1)
    basis = vraag_getal("Wat is de basiswaarde? ")
    procent = vraag_getal(f"Met hoeveel % neemt het {woord}? ")
    factor = 1 + richting * procent / 100
    antwoord = basis * factor
    toon(f"{basis:g} neemt {woord} met {procent:g}%; hoeveel is het nu?", f"{antwoord:.2f}",
         f"1 {teken} {procent / 100:g} = {factor:g}; {factor:g} x {basis:g} = {antwoord:.2f}")


def verandering(toename):
    oud = vraag_getal("Wat was de oude waarde? ")
    nieuw = vraag_getal("Wat is de nieuwe waarde? ")
    if oud == 0:
        print("Let op: oude waarde mag niet 0 zijn.")
        return
    factor = nieuw / oud
    if toename:
        woord, procent, som = "toename", (factor - 1) * 100, f"({factor:.4f} - 1)"
    else:
        woord, procent, som = "afname", (1 - factor) * 100, f"(1 - {factor:.4f})"
    toon(f"van {oud:g} naar {nieuw:g}, hoeveel % {woord}?", f"{procent:.2f}%",
         f"{nieuw:g} : {oud:g} = {factor:.4f}; {som} x 100 = {procent:.2f}%")


def oude_waarde(toename):
    woord, teken, richting = ("toe", "+", 1) if toename else ("af", "-", -1)
    nieuw = vraag_getal(f"Wat is de nieuwe waarde (na {woord}name)? ")
    procent = vraag_getal(f"Met hoeveel % is het {woord}genomen? ")
    factor = 1 + richting * procent / 100
    if factor == 0:
        print("Let op: na een afname van 100% is de oude waarde niet te berekenen.")
        return
    oud = nieuw / factor
    toon(f"nieuw = {nieuw:g} na {woord}name van {procent:g}%; wat was oud?", f"{oud:.2f}",
         f"oud = nieuw / (1 {teken} {procent / 100:g}) = {nieuw:g} / {factor:g} = {oud:.2f}")


OPTIES = {
    "1": percentage_van,
    "2": hoeveel_procent,
    "3": lambda: nieuwe_waarde(toename=True),
    "4": lambda: nieuwe_waarde(toename=False),
    "5": lambda: verandering(toename=True),
    "6": lambda: verandering(toename=False),
    "7": lambda: oude_waarde(toename=True),
    "8": lambda: oude_waarde(toename=False),
}


def main():
    print("Welkom bij de Procente App!")
    while True:
        print()
        print(MENU)
        keuze = input("Welke optie kies je? ").strip()
        if keuze == "0":
            print("Programma beëindigd. Tot ziens!")
            return
        if keuze in OPTIES:
            OPTIES[keuze]()
        else:
            print("Onbekende keuze. Probeer opnieuw.")


if __name__ == "__main__":
    main()
