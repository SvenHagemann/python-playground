"""
TicTacToe Game - Objektorientierte Implementierung
Eine vollständige Klasse für ein Tic-Tac-Toe Spiel
"""


class TicTacToe:
    """Hauptklasse für das Tic-Tac-Toe Spiel"""
    
    def __init__(self):
        """Initialisiert das Spiel mit einem leeren Spielbrett und Spieler X"""
        self.board = self._create_board()
        self.current_player = "X"
    
    @staticmethod
    def _create_board():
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
    
    def print_board(self):
        """Gibt das aktuelle Spielbrett in der Konsole aus"""
        for row in self.board:
            print("|".join(row))
            print("-" * 5)
    
    def make_move(self, row, col):
        """
        Führt einen Zug durch
        
        Args:
            row (int): Zeile (0-2)
            col (int): Spalte (0-2)
            
        Returns:
            bool: True wenn der Zug gültig war, False sonst
        """
        if self.board[row][col] == " ":
            self.board[row][col] = self.current_player
            return True
        else:
            return False
    
    def check_winner(self):
        """
        Überprüft, ob es einen Gewinner gibt
        
        Returns:
            str: "X" oder "O" wenn es einen Gewinner gibt, None sonst
        """
        # Überprüfen der Zeilen
        for row in self.board:
            if row[0] == row[1] == row[2] != " ":
                return row[0]
        
        # Überprüfen der Spalten
        for col in range(3):
            if self.board[0][col] == self.board[1][col] == self.board[2][col] != " ":
                return self.board[0][col]
        
        # Überprüfen der Diagonalen
        if self.board[0][0] == self.board[1][1] == self.board[2][2] != " ":
            return self.board[0][0]
        if self.board[0][2] == self.board[1][1] == self.board[2][0] != " ":
            return self.board[0][2]
        
        return None
    
    def is_board_full(self):
        """
        Überprüft, ob das Spielbrett voll ist (Unentschieden)
        
        Returns:
            bool: True wenn das Bett voll ist, False sonst
        """
        for row in self.board:
            if " " in row:
                return False
        return True
    
    def switch_player(self):
        """Wechselt den aktuellen Spieler"""
        self.current_player = "O" if self.current_player == "X" else "X"
    
    def play(self):
        """Startet die Spielschleife"""
        while True:
            self.print_board()
            
            try:
                row = int(input(f"Spieler {self.current_player}, wähle eine Zeile (0-2): "))
                col = int(input(f"Spieler {self.current_player}, wähle eine Spalte (0-2): "))
                
                if row < 0 or row > 2 or col < 0 or col > 2:
                    print("Ungültige Eingabe! Bitte eine Zahl zwischen 0 und 2 eingeben.")
                    continue
                
                if not self.make_move(row, col):
                    print("Ungültiger Zug! Versuche es erneut.")
                    continue
                    
            except ValueError:
                print("Ungültige Eingabe! Bitte eine Zahl zwischen 0 und 2 eingeben.")
                continue
            
            winner = self.check_winner()
            if winner:
                self.print_board()
                print(f"Spieler {winner} hat gewonnen!")
                break
            
            if self.is_board_full():
                self.print_board()
                print("Das Spiel ist unentschieden!")
                break
            
            self.switch_player()


if __name__ == "__main__":
    game = TicTacToe()
    game.play()
