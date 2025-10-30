import csv
from datetime import datetime
file="Income_and_expenditures.csv"

def view_expenses():
    try:
        with open(file,"r")as f:
            reader=csv.reader(f)
            for row in reader:
                print(row)
    except FileNotFoundError:
        print("No expenses recorded")

def colnames():
    try:
        with open(file,"r",newline='')as f:
            reader=csv.reader(f)
            col=next(reader)
            print(col)
    except FileNotFoundError:
        print("no file found")

#while True:
    #view_expenses()

colnames()