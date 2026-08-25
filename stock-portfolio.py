# Task 2: Stock Portfolio Tracker

import csv


stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "AMZN": 190,
    "MSFT": 420,
    "META": 500
}

portfolio = []
total_investment = 0

print("===================================")
print("       STOCK PORTFOLIO TRACKER")
print("===================================")

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")

# Number of different stocks
n = int(input("\nHow many stocks do you want to add? "))

for i in range(n):
    print(f"\nStock {i + 1}")

    stock_name = input("Enter stock name: ").upper()

    if stock_name in stock_prices:
        quantity = int(input("Enter quantity: "))

        price = stock_prices[stock_name]
        investment = price * quantity

        total_investment += investment

        portfolio.append([
            stock_name,
            quantity,
            price,
            investment
        ])

        print(f"Price per share: ${price}")
        print(f"Investment: ${investment}")

    else:
        print("Invalid stock name!")
        print("Please choose a stock from the available stocks.")


print("\n===================================")
print("          YOUR PORTFOLIO")
print("===================================")

print(f"{'Stock':<10}{'Quantity':<10}{'Price':<10}{'Investment'}")
print("-" * 45)

for item in portfolio:
    print(f"{item[0]:<10}{item[1]:<10}{item[2]:<10}${item[3]}")

print("-" * 45)
print(f"Total Investment: ${total_investment}")


choice = input("\nDo you want to save the result to a CSV file? (yes/no): ").lower()

if choice == "yes":
    with open("stock_portfolio.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["Stock", "Quantity", "Price", "Investment"])

        for item in portfolio:
            writer.writerow(item)

        writer.writerow([])
        writer.writerow(["Total Investment", "", "", total_investment])

    print("Portfolio saved successfully!")
    print("File name: stock_portfolio.csv")

else:
    print("Portfolio was not saved.")

print("\nThank you for using Stock Portfolio Tracker!")