# Magic 8-Ball - Ask a question, get randomly picked answer

import random

my_list = ["Yes,definietly", "Ask again later",
           "No chance", "You can do it!", "Bruh! just leave it"]

while True:
    question = input("Question: ").strip().lower()
    if question == "quit":
        print("Quit!")
        break
    elif question == "":
        continue
    else:
        print(random.choice(my_list))
