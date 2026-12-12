# Mini-RPG - Version 1
# Hauptmenü mit Hauptschleife und Beenden

import random

def angriff(min_schaden, max_schaden):
    schaden = random.randint(5, 30)
    return schaden

#funktion zum heilen
def heilen(leben):
    leben = leben + 30
    if leben > 100:
        leben = 100
    return leben

# auswertung
def auswertung(besiegt, gold):
    print()
    print("=== SPIELENDE ===")
    print("Besiegte Monster:", besiegt)
    print("Übriges Gold:", gold)


# Spieler-Daten und Inventar (Start: 100 Leben, 20 Gold, 1 Heiltrank)
spieler = {"leben": 100, "gold": 20, "besiegt": 0, "schwert": False}
inventar = {"Heiltrank": 1}

# was der Spieler dabei hat
inventar = {"Heiltrank": 1}

# alle Monster mit ihren Werten
monster = {
    "Schleim": {"leben": 20, "min": 2, "max": 5, "gold": 5},
    "Goblin": {"leben": 35, "min": 4, "max": 8, "gold": 10},
    "Ork": {"leben": 50, "min": 6, "max": 12, "gold": 20}
}
monster_namen = ["Schleim", "Goblin", "Ork"]

# Hauptschleife: läuft, solange der Spieler noch Leben hat
while spieler["leben"] > 0:
    print()
    print("=== MINI-RPG ===")
    print("Leben:", spieler["leben"], "| Gold:", spieler["gold"])
    print()
    print("1 = Kämpfen")
    print("2 = Shop")
    print("3 = Inventar")
    print("4 = Heiltrank benutzen")
    print("5 = Beenden")

    wahl = input("Deine Wahl: ")

    if wahl == "1":
        nummer = random.randint(0, 2)
        name = monster_namen[nummer]
        monster_leben = monster[name]["leben"]
        print("Ein", name, "taucht auf!")

        # solange beide leben
        while monster_leben > 0 and spieler["leben"] > 0:
            print()
            print("Deine Leben:", spieler["leben"], " | Schleim:", monster_leben)
            aktion = input("1 = Angreifen, 2 = Fliehen: ")

            if aktion == "1":
                if spieler["schwert"] == True:
                    schaden = angriff(10, 15)
                else:
                    schaden = angriff(5, 10)
                monster_leben = monster_leben - schaden
                print("Du machst", schaden, "Schaden.")
            elif aktion == "2":
                print("Du bist abgehauen.")
                break
            else:
                print("Bitte 1 oder 2 eingeben.")
                continue

            # Angreifen
            if monster_leben > 0:
                schaden = angriff(2, 5)
                spieler["leben"] = spieler["leben"] - schaden
                print("Der Schleim macht", schaden, "Schaden.")

        # Gewinner entscheiden
        if monster_leben <= 0:
            print("Du hast den Schleim besiegt!")
            spieler["besiegt"] = spieler["besiegt"] + 1
            spieler["gold"] = spieler["gold"] + monster[name]["gold"]
            print("Du bekommst", monster[name]["gold"], "Gold.")

    elif spieler["leben"] <= 0:
            print("GAME OVER")
    elif wahl == "2":
        print("Shop kommt noch.")
    elif wahl == "3":
        print("Inventar kommt noch.")
    elif wahl == "4":
        if inventar["Heiltrank"] > 0:
            spieler["leben"] = heilen(spieler["leben"])
            inventar["Heiltrank"] = inventar["Heiltrank"] - 1
            print("Du hast jetzt", spieler["leben"], "Leben.")
        else:
            print("Du hast keinen Heiltrank.")
    elif wahl == "5":
        print("Spiel beendet.")
        break
    else:
        print("Ungültige Eingabe, bitte 1 bis 5 eingeben.")



# Endbildschirm
auswertung(spieler["besiegt"], spieler["gold"])