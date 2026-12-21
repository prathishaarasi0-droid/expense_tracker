# Expense Tracker

A menu-based Python program to record daily expenses and see where the money goes.

## Features
- Add an expense (date, category, amount), with input checks
- See all expenses, sorted by date
- See the total spent per category
- Monthly summary: total spent, highest category, average per day
- Data saved in `expenses.csv`, so it is there next time
- 16 sample expenses (December 2026), loaded only when the file is empty

## How to run
On your computer (Python 3.7+, no extra packages):

    python expense_tracker.py

In Google Colab: open `expense_tracker.ipynb`, run the cell and allow Google Drive access. The CSV is saved in My Drive.

**Colab link:** `https://colab.research.google.com/github/YOUR-USERNAME/YOUR-REPO/blob/main/expense_tracker.ipynb`

## Output
![All expenses](output1.png)
![Category totals and summary](output2.png)
![Adding an expense and input check](output3.png)

For the current month, the average is taken over the days so far (21 in the run above). For past months it uses all the days of the month.

## What I learned
1. I learned to store data in a CSV file with csv.DictReader and csv.DictWriter.
2. Saving after every new expense means nothing is lost if the program closes suddenly.
3. A dictionary makes it easy to group expenses and total them by category.
4. Input must be validated, because a wrong date or negative amount spoils the totals.
5. Small functions with one job each made the program easier to test and fix.

## Features I would add next
1. Edit and delete an expense that was entered by mistake.
2. Monthly budget for each category, with a warning when it is crossed.
3. Pie and bar charts of spending using matplotlib.
