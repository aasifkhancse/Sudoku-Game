
# 🎮 Sudoku Game | Python Puzzle Application

A classic Sudoku Puzzle Game developed using Python and Object-Oriented Programming (OOP). This project provides an interactive command-line experience where users can solve a 9×9 Sudoku puzzle with real-time number validation and rule enforcement.

---

## 📌 Project Overview

The Sudoku Game is a Python-based puzzle application designed to improve logical thinking and problem-solving skills.

Players need to fill empty cells with numbers from 1 to 9 while following standard Sudoku rules. The application validates each move and prevents modification of predefined numbers.

This project demonstrates practical Python programming concepts, including OOP, 2D lists, conditional statements, loops, input validation, and exception handling.

---

## ✨ Key Features

- 🔢 **9×9 Sudoku Board:** Interactive Sudoku puzzle.
- ✅ **Number Validation:** Accepts numbers between 1 and 9.
- ↔️ **Row Validation:** Prevents duplicate numbers in rows.
- ↕️ **Column Validation:** Prevents duplicate numbers in columns.
- 🧩 **3×3 Grid Validation:** Maintains Sudoku box rules.
- 🔒 **Fixed Cell Protection:** Prevents modification of predefined numbers.
- ⚠️ **Invalid Move Detection:** Displays messages for incorrect entries.
- 🏆 **Completion Detection:** Identifies when all cells are filled.
- 🛡️ **Error Handling:** Handles invalid user inputs.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Core programming language |
| OOP | Application structure |
| 2D Lists | Sudoku board representation |
| Loops | Board traversal |
| Conditional Statements | Validation logic |
| Exception Handling | Input error management |
| Functions and Methods | Organizing game operations |
| VS Code / PyCharm | Development environment |

---

## 📂 Project Structure

```text
Sudoku-Game/
│
├── main.py
├── README.md
└── LICENSE
```

### 📄 File Description

| File | Description |
|---|---|
| `main.py` | Main Python source code containing Sudoku game logic |
| `README.md` | Project documentation |
| `LICENSE` | MIT License information |

---

## ⚙️ Installation & Setup

### 📋 Prerequisites

Make sure the following software is installed:

- Python 3.x
- Python IDE (VS Code / PyCharm)
- Git (optional)

**Note:** No external Python libraries are required.

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/aasifkhancse/Sudoku-Game.git
```

### 2️⃣ Navigate to the Project Directory

```bash
cd Sudoku-Game
```

### 3️⃣ Run the Application

```bash
python main.py
```

---

## 🎯 How to Play

Follow these steps to play the Sudoku game:

1. Start the application.
2. The Sudoku board will appear in the terminal.
3. Enter the desired row number (1–9).
4. Enter the desired column number (1–9).
5. Enter a number between 1 and 9.
6. The application validates your move.
7. Continue until all empty cells are filled.
8. Complete the Sudoku puzzle successfully.

---

## 📖 Sudoku Rules

To solve the puzzle successfully, follow these rules:

- Each row must contain numbers from 1 to 9 without repetition.
- Each column must contain numbers from 1 to 9 without repetition.
- Each 3×3 subgrid must contain numbers from 1 to 9 without repetition.
- Predefined numbers cannot be modified.
- Empty cells must be filled with valid numbers.

---

## 💻 Sample Output

```text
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

---

## 🔄 Application Workflow

```text
             Start Application
                     |
                     v
                Display Board
                     |
                     v
                Enter Row
                     |
                     v
               Enter Column
                     |
                     v
                Enter Number
                     |
                     v
              Validate Input
                     |
              +------+------+
              |             |
            Valid         Invalid
              |             |
              v             v
          Update Board   Show Error
              |             |
              v             |
        Check Sudoku        |
             Rules          |
              |             |
              +-------------+
                     |
                     v
             Check Completion
                     |
               +-----+-----+
               |           |
              Yes          No
               |           |
               v           v
          Game Complete  Continue Game
```

---

## 🧠 Core Concepts Implemented

| Python Concept | Implementation |
|---|---|
| Object-Oriented Programming | Classes and objects |
| 2D Lists | Representing the Sudoku board |
| Encapsulation | Managing board data and game methods |
| Loops | Traversing rows, columns, and grids |
| Conditional Statements | Validating Sudoku rules |
| Functions and Methods | Separating game operations |
| Exception Handling | Handling invalid user input |
| Input Validation | Checking row, column, and number ranges |
| Boolean Logic | Checking valid and invalid moves |

---

## 🎓 Learning Outcomes

Through this project, I practiced:

- Python Object-Oriented Programming.
- 2D list manipulation.
- Problem-solving and logical thinking.
- Conditional logic and loops.
- Input validation and exception handling.
- Designing reusable methods and classes.
- Implementing Sudoku validation rules.
- Developing interactive command-line applications.

---

## 🚀 Future Enhancements

The following features can be added in future versions:

- 🖥️ Graphical User Interface (GUI) using Tkinter.
- 🎚️ Multiple difficulty levels (Easy, Medium, Hard).
- ⏱️ Sudoku timer and score tracking.
- 💡 Hint and solution system.
- 🎲 Automatic new puzzle generation.
- 🔄 Restart and reset functionality.
- 📊 Player performance tracking.
- 💾 Save and resume game progress.
- 🏆 Leaderboard functionality.

---

## 👨‍💻 Author

**Aasif Khan**

- GitHub Profile: [@aasifkhancse](https://github.com/aasifkhancse)
- Project Repository: [Sudoku Game](https://github.com/aasifkhancse/Sudoku-Game)

---

## 📄 License

This project is available under the **MIT License**.

See the [LICENSE](LICENSE) file for details.

---

## ⭐ Support

If you find this project useful, consider giving the repository a ⭐ star on GitHub!

Your support is appreciated.

**Developed with Python by Aasif Khan.** 🐍
