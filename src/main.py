import random


class TicTacToe:
    def __init__ (self):
        self.board = [' '] * 10         # Game's borad is considered a 1D array. index 0 is ignored.
        self.current_player = self.get_random_first_player()

    def swap_player(self):
        self.current_player = "O" if self.current_player == "X" else "X"
        return self.current_player

    def show_board(self):
        print("\n")
        rows = [[self.board[i+j] for i in range(1, 4)] for j in range(0, 7, 3)]
        for row in rows:
            print(row)
        print("\n")

    def fix_spot(self, cell, player):
        self.board[cell] = player

    def is_board_filled(self):
        if ' ' not in self.board[1:]:
            return True
        return False

    def check_player_win(self):
        win_combinations = [
            (1, 2, 3), (4, 5, 6), (7, 8, 9),  # rows
            (1, 4, 7), (2, 5, 8), (3, 6, 9),  # columns
            (1, 5, 9), (3, 5, 7)              # diagonals
        ]
        for combo in win_combinations:
            if (self.board[combo[0]] == self.board[combo[1]] == self.board[combo[2]] == self.current_player):
                return True
        return False

    def get_random_first_player(self):
        return "X" if random.randint(0, 1) == 0 else "O"

    def start(self):
        while True:
            self.show_board()

            try:
                cell = int(input(f"Player {self.current_player}, enter a cell (1-9): "))
                if cell in range(1, 10) and self.board[cell] == ' ':
                    self.fix_spot(cell, self.current_player)

                    if self.check_player_win():
                        self.show_board()
                        print(f"Player {self.current_player} wins!")
                        break

                    if self.is_board_filled():
                        self.show_board()
                        print("It's a tie!")
                        break

                    self.swap_player()

                else:
                    print("Cell already taken or invalid! Please try again.")
            except ValueError:
                print("Invalid input! Please enter a number between 1 and 9.")


if __name__ == "__main__":
    game = TicTacToe()
    game.start()