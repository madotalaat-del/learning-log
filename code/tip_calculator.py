def calculate_tip(bill, percent):
    return bill * percent / 100

bill = float(input("Bill amount: "))
percent = float(input("Tip percentage: "))

tip = calculate_tip(bill, percent)
print(f"Tip: ${tip:.2f}")