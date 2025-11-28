import random
import time


class TicTacToe:
    WIN_COMBINATIONS = [
        (1, 2, 3), (4, 5, 6), (7, 8, 9),  # rows
        (1, 4, 7), (2, 5, 8), (3, 6, 9),  # columns
        (1, 5, 9), (3, 5, 7)              # diagonals
    ]

    def __init__ (self, mode='pvp', difficulty='medium'):
        self.board = [' '] * 10                                             # Game's borad is considered a 1D array. index 0 is ignored.
        self.current_player = self.get_random_first_player()
        self.mode = mode                                                    # 'pvp' or 'pvc' (player vs computer)
        self.difficulty = difficulty                                        # 'easy', 'medium', 'hard'
        self.computer = 'O'                                                 # Computer always plays as O
        self.human = 'X'                                                    # Human always plays as X

    def swap_player(self):
        self.current_player = "O" if self.current_player == "X" else "X"
        return self.current_player

    def show_board(self):
        print("\n")
        for i in range(1, 10, 3):
            # Show cell content or cell number if empty
            cell1 = self.board[i] if self.board[i] != ' ' else str(i)
            cell2 = self.board[i+1] if self.board[i+1] != ' ' else str(i+1)
            cell3 = self.board[i+2] if self.board[i+2] != ' ' else str(i+2)
            print(f" {cell1} | {cell2} | {cell3} ")
            if i < 7:  # Don't print separator after last row
                print("-----------")
        print("\n")

    def fix_spot(self, cell, player):
        self.board[cell] = player

    def is_board_filled(self):
        return ' ' not in self.board[1:]

    def check_win(self, player=None):
        """Check if a player has won. If player=None, check current player."""
        player = player if player is not None else self.current_player
        for combo in self.WIN_COMBINATIONS:
            if (self.board[combo[0]] == self.board[combo[1]] == self.board[combo[2]] == player):
                return True
        return False

    def get_random_first_player(self):
        return "X" if random.randint(0, 1) == 0 else "O"

    def reset_game(self):
        """Reset the board for a new game"""
        self.board = [' '] * 10
        self.current_player = self.get_random_first_player()

    def get_available_cells(self):
        """Return list of available cell indices"""
        return [i for i in range(1, 10) if self.board[i] == ' ']

    def find_winning_move(self, player):
        """Find a cell that would win the game for the player"""
        for cell in self.get_available_cells():
            self.board[cell] = player
            if self.check_win(player):
                self.board[cell] = ' '  # Undo the test move
                return cell
            self.board[cell] = ' '  # Undo the test move
        return None

    def computer_move_easy(self):
        """Easy AI: Random move"""
        available = self.get_available_cells()
        return random.choice(available) if available else None

    def computer_move_medium(self):
        """Medium AI: Win if possible, block opponent, then strategic positioning"""
        # 1. Try to win
        move = self.find_winning_move(self.computer)
        if move:
            return move

        # 2. Block opponent from winning
        move = self.find_winning_move(self.human)
        if move:
            return move

        # 3. Take center if available
        if self.board[5] == ' ':
            return 5

        # 4. Take a corner
        corners = [1, 3, 7, 9]
        available_corners = [c for c in corners if self.board[c] == ' ']
        if available_corners:
            return random.choice(available_corners)

        # 5. Take any edge
        edges = [2, 4, 6, 8]
        available_edges = [e for e in edges if self.board[e] == ' ']
        if available_edges:
            return random.choice(available_edges)

        return None

    def minimax(self, is_maximizing, alpha=-float('inf'), beta=float('inf')):
        """Minimax algorithm with alpha-beta pruning for unbeatable AI"""
        # Check terminal states
        if self.check_win(self.computer):
            return 1
        if self.check_win(self.human):
            return -1
        if self.is_board_filled():
            return 0

        if is_maximizing:
            best_score = -float('inf')
            for cell in self.get_available_cells():
                self.board[cell] = self.computer
                score = self.minimax(False, alpha, beta)
                self.board[cell] = ' '
                best_score = max(score, best_score)
                alpha = max(alpha, best_score)
                if beta <= alpha:
                    break  # Beta cutoff
            return best_score
        else:
            best_score = float('inf')
            for cell in self.get_available_cells():
                self.board[cell] = self.human
                score = self.minimax(True, alpha, beta)
                self.board[cell] = ' '
                best_score = min(score, best_score)
                beta = min(beta, best_score)
                if beta <= alpha:
                    break  # Alpha cutoff
            return best_score

    def computer_move_hard(self):
        """Hard AI: Unbeatable using minimax algorithm with alpha-beta pruning"""
        best_score = -float('inf')
        best_move = None

        for cell in self.get_available_cells():
            self.board[cell] = self.computer
            score = self.minimax(False, -float('inf'), float('inf'))
            self.board[cell] = ' '

            if score > best_score:
                best_score = score
                best_move = cell

        return best_move

    def get_computer_move(self):
        """Get computer's move based on difficulty level"""
        if self.difficulty == 'easy':
            return self.computer_move_easy()
        elif self.difficulty == 'medium':
            return self.computer_move_medium()
        elif self.difficulty == 'hard':
            return self.computer_move_hard()
        return None

    def start(self):
        """Start the game and return the result ('X', 'O', or 'tie')"""
        print(f"\n{'='*40}")
        if self.mode == 'pvc':
            print(f"Player vs Computer - Difficulty: {self.difficulty.capitalize()}")
            print(f"You are X, Computer is O")
        else:
            print("Player vs Player")
        print(f"{'='*40}")

        while True:
            self.show_board()

            # Computer's turn
            if self.mode == 'pvc' and self.current_player == self.computer:
                print("Computer is thinking...")
                time.sleep(1.5)  # Simulate thinking time
                cell = self.get_computer_move()
                if cell:
                    self.fix_spot(cell, self.current_player)
                    print(f"Computer chose cell {cell}")

                    if self.check_win():
                        self.show_board()
                        print("Computer wins!")
                        return 'O'

                    if self.is_board_filled():
                        self.show_board()
                        print("It's a tie!")
                        return 'tie'

                    self.swap_player()
            # Human's turn
            else:
                try:
                    player_label = "Player X" if self.mode == 'pvc' else f"Player {self.current_player}"
                    cell = int(input(f"{player_label}, enter a cell (1-9): "))
                    if cell in range(1, 10) and self.board[cell] == ' ':
                        self.fix_spot(cell, self.current_player)

                        if self.check_win():
                            self.show_board()
                            winner_label = "You win!" if self.mode == 'pvc' else f"Player {self.current_player} wins!"
                            print(winner_label)
                            return self.current_player

                        if self.is_board_filled():
                            self.show_board()
                            print("It's a tie!")
                            return 'tie'

                        self.swap_player()

                    else:
                        print("Cell already taken or invalid! Please try again.")
                except ValueError:
                    print("Invalid input! Please enter a number between 1 and 9.")


def get_game_settings():
    """Get game mode and difficulty settings from user"""
    print("\n" + "="*40)
    print("Welcome to Tic-Tac-Toe!")
    print("="*40)

    # Select game mode
    print("\nSelect game mode:")
    print("1. Player vs Player")
    print("2. Player vs Computer")

    while True:
        try:
            mode_choice = int(input("Enter choice (1 or 2): "))
            if mode_choice in [1, 2]:
                break
            print("Invalid choice! Please enter 1 or 2.")
        except ValueError:
            print("Invalid input! Please enter 1 or 2.")

    mode = 'pvp' if mode_choice == 1 else 'pvc'
    difficulty = 'medium'  # default

    # Select difficulty if playing against computer
    if mode == 'pvc':
        print("\nSelect difficulty:")
        print("1. Easy")
        print("2. Medium")
        print("3. Hard")

        while True:
            try:
                diff_choice = int(input("Enter choice (1, 2, or 3): "))
                if diff_choice in [1, 2, 3]:
                    break
                print("Invalid choice! Please enter 1, 2, or 3.")
            except ValueError:
                print("Invalid input! Please enter 1, 2, or 3.")

        difficulty_map = {1: 'easy', 2: 'medium', 3: 'hard'}
        difficulty = difficulty_map[diff_choice]

    return mode, difficulty


def play_game():
    """Main game loop with replay functionality"""
    mode, difficulty = get_game_settings()

    # Track statistics across multiple rounds
    stats = {'X': 0, 'O': 0, 'tie': 0}

    game = TicTacToe(mode=mode, difficulty=difficulty)

    while True:
        result = game.start()
        stats[result] += 1

        # Display statistics
        print(f"\n{'='*40}")
        print("Game Statistics:")
        if mode == 'pvc':
            print(f"Your wins: {stats['X']}")
            print(f"Computer wins: {stats['O']}")
            print(f"Ties: {stats['tie']}")
        else:
            print(f"Player X wins: {stats['X']}")
            print(f"Player O wins: {stats['O']}")
            print(f"Ties: {stats['tie']}")
        print(f"{'='*40}")

        while True:
            play_again = input("\nPlay again? (y/n): ").lower().strip()
            if play_again in ['y', 'n', 'yes', 'no']:
                break
            print("Please enter 'y' or 'n'.")

        if play_again in ['n', 'no']:
            break

        # Reset for new round
        game.reset_game()

    print("\nThanks for playing!")


if __name__ == "__main__":
    play_game()