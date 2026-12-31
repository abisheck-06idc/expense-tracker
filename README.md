# Expense Tracker

A command-line app to track daily expenses, built with Python.

## Features
- Add, view and delete expenses
- Total spent and category-wise total
- Find the highest expense
- Data is saved in a JSON file, so it stays after closing the program
- Input validation and error handling (invalid amount, corrupt file, empty list)

## Concepts Used
Python OOP (classes and objects), functions, dictionaries, file handling, JSON, try/except

## Requirements
Python 3.8 or above. No extra libraries are needed.

## How to Run
1. Install Python 3 from python.org
2. Download `expense_tracker.py`
3. Open a terminal in that folder and run:

```
python expense_tracker.py
```

## Sample Run
```
1. Add expense
2. View all expenses
3. Total spent
4. Category-wise total
5. Delete an expense
6. Highest expense
7. Exit
Choose: 1
Item: tea
Category: food
Amount: 20
Added.
```

## Project Structure
```
expense-tracker/
├── expense_tracker.py
├── README.md
```
`expenses.json` is created automatically when you add the first expense.

## Future Improvements
- Add a date for each expense
- Monthly report
- Simple web version using FastAPI

## Author
Abisheck, B.E. CSE (AI and ML)
