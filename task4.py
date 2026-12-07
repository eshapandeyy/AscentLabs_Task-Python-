# Campus Slang Dictionary

def partition():
    print("-------------------------------")


def slang_meaning(slangs):   # for slang meaning
    slang_mean = input("Enter the slang: ").strip().lower()
    if slang_mean in slangs:
        meaning = slangs.get(slang_mean)
        print(f"{slang_mean} means: {meaning}")
    else:
        print("Meaning not in the Dictionary!")
    partition()


def new_slang_meaning():  # for new slang and it meaning
    new_slang = input("Enter new slang name: ").strip().lower()
    new_meaning = input("Enter new slang meaning: ")
    slangs[new_slang] = new_meaning
    print("New slang added!")
    partition()


slangs = {
    "bet": "okay or consider it done",
    "mid": "medicore, not terrible but definitely not impressive",
    "mog": "to outshine someone",
    "crash out": "to lose patient and react dramatically"
}
print("-------Slangs in Dictionary------")
for key in slangs:
    print(key, end="\n")
print("-------------Choice-------------------")
print("1. To know the meaning of slang\n2. To add new slang\n3.Quit")
while True:
    number = input("Enter the choice number: ")
    match number:
        case "1":
            slang_meaning(slangs)
        case "2":
            new_slang_meaning()
        case "3":
            print("Thank You!")
            break
        case _:
            print("Enter valid choice number!")
            partition()
