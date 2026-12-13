🎮 Sudoku Game | Python

A classic Sudoku Puzzle Game developed using Python and Object-Oriented Programming (OOP). This project provides an interactive command-line experience where users can solve a 9×9 Sudoku puzzle with real-time number validation and rule enforcement.

---

📌 Project Overview

The Sudoku Game is a Python-based puzzle application designed to improve logical thinking and problem-solving skills.

Players need to fill empty cells with numbers from 1 to 9 while following standard Sudoku rules. The application validates each move and prevents modification of predefined numbers.

✨ Key Features

- 9×9 Sudoku Board: Interactive Sudoku puzzle.
- Number Validation: Accepts numbers between 1 and 9.
- Row Validation: Prevents duplicate numbers in rows.
- Column Validation: Prevents duplicate numbers in columns.
- 3×3 Grid Validation: Maintains Sudoku box rules.
- Fixed Cell Protection: Prevents modification of predefined numbers.
- Invalid Move Detection: Displays messages for incorrect entries.
- Completion Detection: Identifies when all cells are filled.
- Error Handling: Handles invalid user inputs.

🛠️ Technologies Used
```text
Technology| Purpose
Python 3| Core programming language
OOP| Application structure
Lists| Sudoku board representation
Loops| Board traversal
Conditional Statements| Validation logic
Exception Handling| Input error management
```
📂 Project Structure
```
Sudoku-Game/
│
├── main.py
├── README.md
└── LICENSE
```
⚙️ Installation & Setup

1. Clone the Repository
```
git clone https://github.com/aasifkhancse/Sudoku-Game.git
```
2. Navigate to the Project Directory
```
cd Sudoku-Game
```
3. Run the Application
```
python main.py
```

No external Python libraries are required.

🎯 How to Play

1. Run the application.
2. The Sudoku board will appear in the terminal.
3. Enter the desired row number (1–9).
4. Enter the desired column number (1–9).
5. Enter a number between 1 and 9.
6. The application validates your move.
7. Continue until all empty cells are filled.

📖 Sudoku Rules

To solve the puzzle successfully:

- Each row must contain numbers from 1 to 9 without repetition.
- Each column must contain numbers from 1 to 9 without repetition.
- Each 3×3 subgrid must contain numbers from 1 to 9 without repetition.
- Predefined numbers cannot be modified.

💻 Sample Output
```
=========================
          SUDOKU
=========================
5 3 . | . 7 . | . . .
6 . . | 1 9 5 | . . .
. 9 8 | . . . | . 6 .
-------------------------
8 . . | . 6 . | . . 3
4 . . | 8 . 3 | . . 1
7 . . | . 2 . | . . 6
-------------------------
. 6 . | . . . | 2 8 .
. . . | 4 1 9 | . . 5
. . . | . 8 . | . 7 9
=========================
```
🚀 Future Enhancements

The following features can be added in future versions:

- Graphical User Interface (GUI) using Tkinter.
- Multiple difficulty levels (Easy, Medium, Hard).
- Sudoku timer and score tracking.
- Hint and solution system.
- New puzzle generation.
- Restart and reset functionality.
- Player performance tracking.

🎓 Learning Outcomes

Through this project, I practiced:

- Python Object-Oriented Programming.
- 2D list manipulation.
- Problem-solving and logical thinking.
- Conditional logic and loops.
- Input validation and exception handling.
- Designing reusable methods and classes.

👨‍💻 Author

Aasif Khan

GitHub:
```
https://github.com/aasifkhancse
```

Project Repository: 
```
https://github.com/aasifkhancse/Sudoku-Game
```

📄 License

This project is available for educational and learning purposes under the MIT License.

---

⭐ If you find this project useful, consider giving it a star on GitHub!

Developed with Python by Aasif Khan
