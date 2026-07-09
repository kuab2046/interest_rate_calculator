print("Hello, we will calculate how much will you earn on our saving account")

while True:
    start_amount = input("Enter your starting account balance: ")
    try:
        start_amount = float(start_amount)
        if start_amount > 0:
            break
        else:
            print("You can not enter a negative value")
    except ValueError:
        print("Please enter a numeric value")

while True:
    interest_rate = input("Enter your year to year interest rate (%): ")
    try:
        interest_rate = float(interest_rate)
        if interest_rate > 0:
            break
        else:
            print("You can not enter a negative value")
    except ValueError:
        print("Please enter a numeric value")

interest_rate = interest_rate*0.01
interest_rate_month_to_month = interest_rate/12

print("We calculate interest on the savings account every month; the year has 12 months.")

while True:
    lenght_of_proces = input("How long will would you want to keep your savings account? (in months): ")
    try:
        lenght_of_proces = float(lenght_of_proces)
        if lenght_of_proces > 0:
            break
        else:
            print("You can not enter a negative value")
    except ValueError:
        print("Please enter a numeric value")

while True:
    is_extra_payment = input("Are you going to transfer additional monthly payments? (Y/N): ")
    if is_extra_payment == "N" or is_extra_payment == "Y":
        break
    print("Please enter (Y) or (N)")

if is_extra_payment == "N":
    base_final_amount = (1+interest_rate_month_to_month)**(lenght_of_proces)*start_amount
    extra_final_amount = 0
    value_of_extra_payments = 0
else:
    print("your first payment must be placed with your starting bank balance")
    base_final_amount = (1 + interest_rate_month_to_month) ** (lenght_of_proces) * start_amount
    while True:
        value_of_extra_payments = input("Enter how much will your extra monthly payment be: ")
        try:
            value_of_extra_payments = float(value_of_extra_payments)
            if value_of_extra_payments > 0:
                break
        except ValueError:
            print("Please enter a positive value")
    extra_final_amount = value_of_extra_payments*((1-((1+interest_rate_month_to_month)**lenght_of_proces))/(1-(1+interest_rate_month_to_month)))


base_final_amount = round(base_final_amount,2)
extra_final_amount = round(extra_final_amount,2)

final_amount = round(base_final_amount+extra_final_amount,2)

pure_gain = round(final_amount-(lenght_of_proces*value_of_extra_payments+start_amount),2)

print(f"Your final amount is: {final_amount} pln")
print(f"your pure gain is {pure_gain} pln")
