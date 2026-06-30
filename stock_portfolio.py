stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320,
    "AMZN": 150
}

portfolio = {}
total = 0

print("===== STOCK PORTFOLIO TRACKER =====")

while True:
    stock = input("Enter Stock Name (or 'done'): ").upper()

    if stock == "DONE":
        break

    if stock not in stocks:
        print("Stock not available.")
        continue

    qty = int(input("Enter Quantity: "))
    portfolio[stock] = qty

for stock, qty in portfolio.items():
    value = stocks[stock] * qty
    total += value

print("\nPortfolio Summary")
print("---------------------")
for stock, qty in portfolio.items():
    print(f"{stock} : {qty} shares = ${stocks[stock]*qty}")

print("---------------------")
print("Total Investment = $", total)

choice = input("Save result to file? (y/n): ")

if choice.lower() == "y":
    with open("portfolio.txt", "w") as file:
        file.write("Portfolio Summary\n")
        for stock, qty in portfolio.items():
            file.write(f"{stock} : {qty} shares = ${stocks[stock]*qty}\n")
        file.write(f"\nTotal Investment = ${total}")

    print("Saved to portfolio.txt")