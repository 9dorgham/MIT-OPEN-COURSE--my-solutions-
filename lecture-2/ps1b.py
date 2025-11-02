# What you earn per year
yearly_salary = input("Enter your yearly salary: ")
# home cost and down payment
cost_of_dream_home = float(input("Enter the cost of your dream home: "))
down_payment_percentage = 0.25
portion_down_payment = cost_of_dream_home * down_payment_percentage
#saving
portion_saved = float(input("Enter the portion of your salary to save, as a decimal: "))
amount_saved = 0.0
monthes_needed = 0
annual_rate = 0.05
semin_annual_raise = float(input("Enter the semi-annual raise, as a decimal: "))


#monthly salary
monthly_salary = float(yearly_salary) / 12

while amount_saved < portion_down_payment:
    #monthly savings
    monthly_saving = monthly_salary * portion_saved
    #investment return
    investment_return = amount_saved * (annual_rate / 12)
    # Apply semi-annual raise
    if monthes_needed % 6 == 0 and monthes_needed != 0:
        monthly_salary = monthly_salary * (1 + semin_annual_raise)
    #total amount saved after each month
    amount_saved += monthly_saving + investment_return
    monthes_needed += 1    
print("Number of months needed: ", monthes_needed)