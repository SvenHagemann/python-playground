"""
Spiellogik für Tic-Tac-Toe
Funktionen für Züge, Gewinner-Überprüfung und Spielstatus
"""


def make_move(board, row, col, player):
    """
    Führt einen Zug durch
    
    Args:
        board (list): Das Spielbrett
        row (int): Zeile (0-2)
        col (int): Spalte (0-2)
        player (str): Der aktuelle Spieler ("X" oder "O")
        
    Returns:
        bool: True wenn der Zug gültig war, False sonst
    """
    if board[row][col] == " ":
        board[row][col] = player
        return True
    else:
        return False


def check_winner(board):
    """
    Überprüft, ob es einen Gewinner gibt
    
    Args:
        board (list): Das Spielbrett
        
    Returns:
        str: "X" oder "O" wenn es einen Gewinner gibt, None sonst
    """
    # Überprüfen der Zeilen
    for row in board:
        if row[0] == row[1] == row[2] != " ":
            return row[0]
    
    # Überprüfen der Spalten
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] != " ":
            return board[0][col]
    
    # Überprüfen der Diagonalen
    if board[0][0] == board[1][1] == board[2][2] != " ":
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != " ":
        return board[0][2]
    
    return None


def is_board_full(board):
    """
    Überprüft, ob das Spielbrett voll ist (Unentschieden)
    
    Args:
        board (list): Das Spielbrett
        
    Returns:
        bool: True wenn das Bett voll ist, False sonst
    """
    for row in board:
        if " " in row:
            return False
    return True
