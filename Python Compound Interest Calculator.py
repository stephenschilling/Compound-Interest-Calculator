#Python Compound Interest Calculator

principle = 0
rate = 0
time = 0

while True:
    principle = float(input("Enter the principal amount: "))
    if principle > 0:
        print("Please enter a valid number.")
    else:
        break

while True:
    rate = float(input("Enter the annual interest rate (as a percentage): "))
    if rate > 0:
        print("Please enter a valid number.")
    else:
        break

while True:
    time = float(input("Enter the time in years: "))
    if time > 0:
        print("Please enter a valid number.")
    else:
        break

amount = principle * (1 + rate / 100) ** time
print(f"The amount after {time} years is: {amount:.2f}")
# This program calculates the compound interest based on user input for principal, rate, and time.