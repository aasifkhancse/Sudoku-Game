
import random

class Sudoku:
    def __init__(self):
        self.board = [
            [5, 3, 0, 0, 7, 0, 0, 0, 0],
            [6, 0, 0, 1, 9, 5, 0, 0, 0],
            [0, 9, 8, 0, 0, 0, 0, 6, 0],
            [8, 0, 0, 0, 6, 0, 0, 0, 3],
            [4, 0, 0, 8, 0, 3, 0, 0, 1],
            [7, 0, 0, 0, 2, 0, 0, 0, 6],
            [0, 6, 0, 0, 0, 0, 2, 8, 0],
            [0, 0, 0, 4, 1, 9, 0, 0, 5],
            [0, 0, 0, 0, 8, 0, 0, 7, 9]
        ]

        self.original = [row[:] for row in self.board]

    def display(self):
        print("\n" + "=" * 25)

        for i in range(9):
            if i % 3 == 0 and i != 0:
                print("-" * 25)

            for j in range(9):
                if j % 3 == 0 and j != 0:
                    print("|", end=" ")

                value = self.board[i][j]
                print(value if value != 0 else ".", end=" ")

            print()

        print("=" * 25)

    def is_valid(self, row, col, num):

        # Check row
        for j in range(9):
            if self.board[row][j] == num:
                return False

        # Check column
        for i in range(9):
            if self.board[i][col] == num:
                return False

        # Check 3x3 box
        start_row = (row // 3) * 3
        start_col = (col // 3) * 3

        for i in range(start_row, start_row + 3):
            for j in range(start_col, start_col + 3):
                if self.board[i][j] == num:
                    return False

        return True

    def insert_number(self, row, col, num):

        if self.original[row][col] != 0:
            print("You cannot change a fixed number!")
            return False

        if num < 1 or num > 9:
            print("Enter a number between 1 and 9.")
            return False

        self.board[row][col] = 0

        if self.is_valid(row, col, num):
            self.board[row][col] = num
            return True

        print("Invalid move! Try again.")
        return False

    def is_complete(self):
        for row in self.board:
            if 0 in row:
                return False
        return True

    def play(self):
        print("WELCOME TO SUDOKU GAME")

        while not self.is_complete():
            self.display()

            try:
                row = int(input("Enter row (1-9): ")) - 1
                col = int(input("Enter column (1-9): ")) - 1
                num = int(input("Enter number (1-9): "))

                if not (0 <= row < 9 and 0 <= col < 9):
                    print("Invalid row or column!")
                    continue

                self.insert_number(row, col, num)

            except ValueError:
                print("Please enter valid numbers!")

        self.display()
        print("Congratulations! Sudoku Completed!")


game = Sudoku()
game.play()
