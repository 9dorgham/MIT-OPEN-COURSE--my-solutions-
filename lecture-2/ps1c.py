# initial deposite
initial_deposit = float(input("Enter the initial deposit: "))
# house cost
house_cost = 800000
# down payment
down_payment = house_cost * 0.25
# months to save
months = 36
# rate of return
r = 0.04

# bisection steps
bisection_steps = 0

low = 0
high = 10000 # represents 100% and s
epsilon  = 100 # acceptable error in dollars

found = False

while low <= high: 
    bisection_steps += 1
    guess = (low + high) // 2
    saving_rate = guess / 10000
    
    final_amount = initial_deposit * ((1 + saving_rate / 12) ** months)
    

    if abs(final_amount - down_payment) <= epsilon :
        found = True
        break
    elif final_amount < down_payment:
        low = guess + 1
    else:
        high = guess - 1

if found:
    print("Best saving rate: ", saving_rate)
    print("Steps in bisection search: ", bisection_steps)
else: 
    print("It is not possible to pay the down payment in three years.")

