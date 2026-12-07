# Tip & Split Calculator

# for $50 bill with 20% tip: 50 x 0.2 = $10
# total tip = bill(tip% / 100)
# total amount  = bill + tip = bill + bill(tip% / 100)

def total_bill(tip_percent, bill_amount):
    def tip(tip_percent, bill_amount):
        tip_value = bill_amount*(tip_percent/100)
        return tip_value
    tip_val = tip(tip_percent, bill_amount)
    return bill_amount+tip_val


step = 1    # to keep track of inputs

while True:

    try:

        if step == 1:
            bill_am = float(
                input("Enter the bill amount: ").replace("$", "").strip())
            step = 2

        if step == 2:
            tip_am = float(
                input("Enter the tip percentage: ").replace("%", "").strip())
            step = 3

        if step == 3:
            person = float(input("Enter number of people: "))

        final = total_bill(tip_am, bill_am)
        per_person = final/person

    # if some exception occurs
    except ValueError:
        print("Enter the amount/percent in numbers!")
    except ZeroDivisionError:
        print("Number of people can't be zero!")

    # everything okay, print the final output
    else:
        print(f"The total bill is: {final: .2f}$")
        print(f"Each person pays: {per_person: .2f}$")
        break
