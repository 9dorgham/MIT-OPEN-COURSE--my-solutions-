# What you earn per year
yearly_salary = input("Enter your yearly salary: ")
# home cost and down payment
cost_of_dream_home = float(input("Enter the cost of your dream home: "))
down_payment_percentage = 0.25
portion_down_payment = cost_of_dream_home * down_payment_percentage
#saving
portion_saved = float(input("Enter the portion of your salary to save, as a decimal: "))
amount_saved = 0.0
year_needed = 0
annual_rate = 0.05


while amount_saved < portion_down_payment:
    #monthly salary
    monthly_salary = float(yearly_salary) / 12
    #monthly savings
    monthly_saving = monthly_salary * portion_saved
    #investment return
    investment_return = amount_saved * (annual_rate / 12)
    #total amount saved after each month
    amount_saved += monthly_saving + investment_return
    year_needed += 1    
print("Number of months needed: ", year_needed)