# Student Gradebook

## Purpose
A command-line gradebook for one class. A teacher can record each student's score,
change or remove it, and get a quick summary of how the class is doing.

## Main features
- **Add, view, update and remove students.** Each student has a name and a score from 0 to 100.
- **Automatic letter grades:** A (80+), B (70+), C (60+), D (50+), F (below 50).
- **Search** for students by full or partial name.
- **Class summary:** number of students, class average, highest and lowest score,
  how many passed (50 or more), and a ranking from highest to lowest score.

## Rules and validation
- Two students cannot have the same name (capital letters are ignored).
- A name cannot be empty.
- A score must be a whole number between 0 and 100.
- Invalid menu choices, text where a number is expected, and names that do not exist
  show an error message and never crash the program.

## How to run
Python 3 is required. Nothing else needs to be installed.

```
python3 main.py
```

Choose an option by typing its number. Choose 7 to exit.

## Authors
btangsri, cprasong
