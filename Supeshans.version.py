# Mini-RPG - Version 2
# Shop und Inventar dazu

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

# inventar anzeigen
def zeige_inventar(inventar):
    print()
    print("=== INVENTAR ===")
    for sache in inventar:
        print(sache, ":", inventar[sache])

# schauen ob genug gold da ist
def genug_gold(gold, preis):
    if gold >= preis:
        return True
    else:
        return False

def weiter():
    input("(Enter drücken zum Weitermachen)")

# Stats (Start: 100 Leben, 20 Gold, 1 Heiltrank)
spieler = {"leben": 100, "gold": 20, "besiegt": 0, "schwert": False}
inventar = {"Heiltrank": 1}

# Inventar
inventar = {"Heiltrank": 1}

# Monsters
monster = {
    "Schleim": {"leben": 20, "min": 2, "max": 5, "gold": 5},
    "Goblin": {"leben": 35, "min": 4, "max": 8, "gold": 10},
    "Ork": {"leben": 50, "min": 6, "max": 12, "gold": 20}
}
monster_namen = ["Schleim", "Goblin", "Ork"]

# Shop
shop = {"Heiltrank": 10, "Schwert": 30}

# Story
print("====================================")
print("       Willkommen beim MINI-RPG")
print("====================================")
print()
print("Du wachst am Rand eines dunklen Waldes auf.")
print("Im Wald wohnen Monster, und die Dorfbewohner haben Angst.")
print("Du hast ein bisschen Gold und einen Heiltrank dabei.")
print()

held = input("Wie heisst dein Held? ")
if held == "":
    held = "Namenloser Held"
# kleines Easter Egg für den Lehrer
if held == "Moritz Feuchter" or held == "Herr Feuchter" or held == "moritz feuchter" or held == "herr feuchter" or held == "momo":
    spieler["gold"] = 5
    print()
    print("Oh, Sie sind ein Lehrer!")
    print("Lehrer verdienen ja schon genug, darum haben Sie nur 5 Gold.")
    print("Viel Glück im Wald, Herr Feuchter.")
# ja dieser text ist von AI, programmiert von uns :)
print()
print("Also gut,", held + ". Das Dorf zählt auf dich!")
print()
print("So funktioniert das Spiel:")
print("- Kämpfe gegen Monster und verdiene Gold.")
print("- Im Shop kannst du Heiltränke und ein Schwert kaufen.")
print("- Wenn deine Leben auf 0 fallen, ist das Spiel vorbei.")
print()
weiter()

# Main game/hauptschleife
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
        nummer = random.randint(0, 2) #ausgesucht welches monster kommt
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
        print()
        print("--- Shop ---")
        print("Der Händler schaut von seiner Zeitung auf.")
        print('"Willkommen! Was darf es sein?"')
        print("Du hast", spieler["gold"], "Gold.")
        print()
        print("1 = Heiltrank (10 Gold pro Stück) - gibt 30 Leben zurück")
        print("2 = Schwert (30 Gold) - mehr Schaden im Kampf")
        print("3 = Zurück ins Dorf")
        kauf = input("Was willst du kaufen? ")

        if kauf == "1":
            # safed falls buchstaben kommen
            try:
                anzahl = int(input("Wie viele Heiltränke willst du? "))
            except:
                print('"Das ist doch keine Zahl", sagt der Händler.')
                continue
            #story von AI, elif schleife ist von uns (schauen sie sich frühere versionen an) :)
            preis = anzahl * 10
            if anzahl <= 0:
                print('"Sehr witzig", sagt der Händler.')
            elif genug_gold(spieler["gold"], preis):
                spieler["gold"] = spieler["gold"] - preis
                inventar["Heiltrank"] = inventar["Heiltrank"] + anzahl
                print("Du hast", anzahl, "Heiltrank/Heiltränke für", preis, "Gold gekauft.")
                print("Du hast jetzt", inventar["Heiltrank"], "Heiltrank/Heiltränke und noch", spieler["gold"], "Gold.")
            else:
                print('"Das kannst du dir nicht leisten", sagt der Händler.')
                print("Das kostet", preis, "Gold, du hast aber nur", spieler["gold"], "Gold.")
                print("Dir fehlen", preis - spieler["gold"], "Gold. Besiege zuerst ein paar Monster.")
        elif kauf == "2":
            if spieler["schwert"] == True:
                print('"Du hast doch schon ein Schwert", sagt der Händler.')
            elif genug_gold(spieler["gold"], 30):
                spieler["gold"] = spieler["gold"] - 30
                spieler["schwert"] = True
                inventar["Schwert"] = 1
                print("Der Händler gibt dir ein glänzendes Schwert.")
                print("Ab jetzt machst du 10 bis 15 Schaden statt 5 bis 10!")
                print("Du hast noch", spieler["gold"], "Gold.")
            else:
                print('"Das kannst du dir nicht leisten", sagt der Händler.')
                print("Das Schwert kostet 30 Gold, du hast aber nur", spieler["gold"], "Gold.")
                print("Dir fehlen", 30 - spieler["gold"], "Gold. Besiege zuerst ein paar Monster.")
        elif kauf == "3":
            print('"Bis zum nächsten Mal!", ruft der Händler.')
        else:
            print('"Wie bitte?", fragt der Händler. Du kannst 1, 2 oder 3 wählen.')
        weiter()

        if kauf == "1":
            # was wenn buchstabe
            try:
                anzahl = int(input("Wie viele Heiltränke? "))
                preis = anzahl * shop["Heiltrank"]

                if anzahl <= 0:
                    print("Bitte eine Zahl grösser als 0 eingeben.")
                elif genug_gold(spieler["gold"], preis):
                    spieler["gold"] = spieler["gold"] - preis
                    inventar["Heiltrank"] = inventar["Heiltrank"] + anzahl
                    print("Du hast", anzahl, "Heiltränke gekauft.")
                else:
                    print("Du hast nicht genug Gold.")
            except ValueError:
                print("Bitte eine Zahl eingeben.")

        elif kauf == "2":
            # restriction auf schwert anzahl
            if spieler["schwert"] == True:
                print("Du hast schon ein Schwert.")
            elif genug_gold(spieler["gold"], shop["Schwert"]):
                spieler["gold"] = spieler["gold"] - shop["Schwert"]
                spieler["schwert"] = True
                inventar["Schwert"] = 1
                print("Du hast ein Schwert gekauft.")
            else:
                print("Du hast nicht genug Gold.")

        elif kauf == "3":
            print("Du gehst aus dem Shop.")
        else:
            print("Bitte 1, 2 oder 3 eingeben.")

    elif wahl == "3":
        zeige_inventar(inventar)

    elif wahl == "4":
        if spieler["leben"] >= 100:
            print("Du hast schon volle Leben, trink ihn lieber später.")
        elif inventar["Heiltrank"] > 0:
            vorher = spieler["leben"]
            spieler["leben"] = heilen(spieler["leben"])
            inventar["Heiltrank"] = inventar["Heiltrank"] - 1
            print("Du trinkst einen Heiltrank.")
            print("Leben vorher:", vorher, "| Leben jetzt:", spieler["leben"])

            if inventar["Heiltrank"] == 0:
                print("Das war dein letzter. Neue gibts im Shop für 10 Gold.")
            else:
                print("Heiltränke übrig:", inventar["Heiltrank"])
        else:
            print("Du hast keinen Heiltrank mehr.")
            print("Im Shop kosten sie 10 Gold.")
        weiter()

    elif wahl == "5":
     print("Spiel beendet.")
     break
    else:
        print("Ungültige Eingabe, bitte 1 bis 5 eingeben.")



# Endbildschirm
auswertung(spieler["besiegt"], spieler["gold"])