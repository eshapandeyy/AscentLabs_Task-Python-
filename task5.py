import os
import json
import datetime
import time

file_path = "C:/Users/eshah/Downloads/eshaaaa/OneDrive/Desktop/Diary.json"


def finding(keyword):
    if not os.path.exists(file_path):
        print("File does not exist")
        return

    with open(file_path, "r") as file:
        entries = file.read()     # makes whole diary page contents into "ONE STRING"

    found = False
    # split() makes a list and stores the contents in the list taking help of the divider
    entry_list = entries.split("-"*50)

    for entry in entry_list:
        if keyword in entry.lower():    # index=0,index=1.... like this it will find keyword
            print(entry.strip())
            found = True

    if found == False:
        print("Keyword not founded!")


def date_new(entry_date):
    contents = {
        "date": entry_date,
        "text": "Feel free to write your thoughts buddy!"
    }
    try:
        with open(file_path, "a") as file:
            file.write(f"{contents['date']}\n{contents['text']}\n")
            file.write("-"*50+"\n")
        print("Appended")
        os.startfile(file_path)
    except FileExistsError:
        print("File already exists!")


print("1. Enter a entry\n"
      "2. Find a entry")
print("--------------------")
choice = input("Choose option 1 or 2: ")
match choice:
    case "1":
        user_date = input("Enter the entry date: ")
        date_new(user_date)
    case "2":
        keyword = input("Type the keyword to find in entry: ").lower()
        finding(keyword)
