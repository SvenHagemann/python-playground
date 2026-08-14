"""
Board Management für Tic-Tac-Toe
Funktionen zur Verwaltung und Ausgabe des Spielbretts
"""


def create_board():
    """
    Erstellt ein leeres 3x3 Spielbrett
    
    Returns:
        list: 3x3 Spielbrett mit leeren Feldern
    """
    board = []
    row = [" ", " ", " "]
    
    for i in range(3):
        board.append(row.copy())
    
    return board


def print_board(board):
    """
    Gibt das aktuelle Spielbrett in der Konsole aus
    
    Args:
        board (list): Das Spielbrett
    """
    for row in board:
        print("|".join(row))  # Kommata durch Pipes ersetzen, um die Spalten zu trennen
        print("-" * 5)
