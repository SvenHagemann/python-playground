# 1. Variablen und Datentypen
# print("Hello, World!")
# print("Ich habe Hallo Welt programmiert!")
# print(True)
# x = 50.0 #float
# x = 50 #int

# print("x =", x)


# 2. String-Indexierung
# x = 'Hallo Welt'
# print(x[0])  # Ausgabe: H
# print(x[6])  # Ausgabe: W
# print(x[-1])  # Ausgabe: t
# print(x[6:])  # Ausgabe: Welt
# print(x[:5])  # Ausgabe: Hallo
# print(x[2:5])  # Ausgabe: llo

# 3. String-Methoden

# y = "Dieser Satz ist recht lang. Wie lang ist er?"

# print(len(y))  # Ausgabe: 44
# print("Der String mit der Variable y hat", len(y), "Zeichen.")  # Strings werden mit + verkettet,    Elemente verschiedener Datentypen mit Komma.

# x = "hallo"
# x = "H" + x[1:]  # Ausgabe: Hallo

# print(x * 10)  # Ausgabe: HalloHalloHalloHalloHalloHalloHalloHalloHalloHallo
# print("Hallo" * 10)  # Ausgabe: HalloHalloHalloHalloHalloHalloHalloHalloHalloHallo
# print("Hallo" + str(10))  # Ausgabe: Hallo10

# print(y.upper())  # Ausgabe: DIESER SATZ IST RECHT LANG. WIE LANG IST ER?
# print(y.lower())  # Ausgabe: dieser satz ist recht lang. wie lang ist er?
# print(y.capitalize())  # Ausgabe: Dieser satz ist recht lang. wie lang ist er?
# print(y.title())  # Ausgabe: Dieser Satz Ist Recht Lang. Wie Lang Ist Er?

# 4. Zahlen und Operatoren
# x = 10

# print(x + 5)  # Ausgabe: 15
# print(x / 2)  # Ausgabe: 5.0 => Typ float
# print(x // 2)  # Ausgabe: 5 => Typ int
# print(x % 2)  # Ausgabe: 0 => Typ int
# print(x % 4)  # Ausgabe: 2 => Typ int

# print(type(x))  # Ausgabe: <class 'int'>
# print(type(x / 2))  # Ausgabe: <class 'float'>

# print(17.31)  # Ausgabe: 17.31

# # Erwartet: True
# # Tatsächlich: False
# print((0.1 + 0.2) == 0.3)

# print(10 ** 2)  # 10 hoch 2, Ausgabe: 100 => Typ int
# print(10 ** 3)  # 10 hoch 3, Ausgabe: 1000 => Typ int

# print(10 ** 0.5)  # 10 hoch 0.5 ≙ √10 (Quadratwurzel), Ausgabe: 3.1622776601683795 => Typ float
# print(10 ** 0.25)  # 10 hoch 0.25 ≙ √√10 (Vierter Wurzel), Ausgabe: 1.7782794100389228 => Typ float

# 5. Benutzerinteraktion
# name = input("Wie heißt du? ")
# print("Hallo,", name, "!")

# euro = float(input("Wie viel Euro hast du? "))
# bath = euro * 38.06
# print("Du hast", bath, "Baht.")
# print("Du hast",bath, "Baht.") # Leerzeichen nach Komma und Punkt sind optional, aber es ist üblich, ein Leerzeichen nach dem Komma zu setzen.

# 6. Bedingungen und Schleifen
# alter = int(input("Wie alt bist du? "))
# anzahl = int(input("Wie viele Tickets möchtest du? "))

# if alter < 18:
#     print(5 * anzahl, "Euro")
# elif alter < 65:
#     print(10 * anzahl, "Euro")
# else:
#     print(7.5 * anzahl, "Euro")

# 7. Listen
# x = [1, 2, 3, 4, 5]



######## TIC TAC TOE - Beide Varianten mit Auswahlmenü: OOP/Modular ###########################################

# Import der Module
from Modules.board import create_board, print_board
from Modules.game_logic import make_move, check_winner, is_board_full
from OOP.game import TicTacToe


def main():
    """Hauptfunktion mit Auswahlmenü"""
    while True:
        show_menu()
        
        try:
            choice = input("Deine Wahl (1 oder 2): ").strip()
            
            if choice == "1":
                print("\n>>> Starte modulare Variante...\n")
                play_game_modular()
            elif choice == "2":
                print("\n>>> Starte OOP-Variante...\n")
                game = TicTacToe()
                game.play()
            else:
                print("Ungültige Eingabe! Bitte 1 oder 2 eingeben.")
                continue
        except ValueError:
            print("Ungültige Eingabe! Bitte 1 oder 2 eingeben.")
            continue
        
        # Nach dem Spiel fragen, ob nochmal spielen
        play_again = input("\nMöchtest du nochmal spielen? (ja/nein): ").strip().lower()
        if play_again not in ["ja", "j", "yes", "y"]:
            print("Danke zum Spielen! Auf Wiedersehen!")
            break


def show_menu():
    """Zeigt das Auswahlmenü an"""
    print("\n" + "=" * 50)
    print("        TIC TAC TOE - Wähle eine Variante")
    print("=" * 50)
    print("1. Modulare Variante (Funktionen in separaten Dateien)")
    print("2. OOP-Variante (Eine Klasse)")
    print("=" * 50)


def play_game_modular():
    """Startet das Tic-Tac-Toe Spiel mit modularen Funktionen"""
    board = create_board()
    current_player = "X"
    
    while True:
        print_board(board)
        
        try:
            row = int(input(f"Spieler {current_player}, wähle eine Zeile (0-2): "))
            col = int(input(f"Spieler {current_player}, wähle eine Spalte (0-2): "))
            if row < 0 or row > 2 or col < 0 or col > 2:
                print("Ungültige Eingabe! Bitte eine Zahl zwischen 0 und 2 eingeben.")
                continue
            else:
                if not make_move(board, row, col, current_player):
                    print("Ungültiger Zug! Versuche es erneut.")
                    continue
        except ValueError:
            print("Ungültige Eingabe! Bitte eine Zahl zwischen 0 und 2 eingeben.")
            continue
            
        winner = check_winner(board)
        if winner:
            print_board(board)
            print(f"Spieler {winner} hat gewonnen!")
            break

        if is_board_full(board):
            print_board(board)
            print("Das Spiel ist unentschieden!")
            break

        current_player = "O" if current_player == "X" else "X"


# Zum Spielen ausführen
if __name__ == "__main__":
    main()
