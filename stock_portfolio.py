
# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

print("================================")
print("   STOCK PORTFOLIO TRACKER")
print("================================")

print("\nAvailable Stocks:")

for stock in stock_prices:
    print(stock, ":", stock_prices[stock])


portfolio = {}

while True:

    stock = input("\nEnter stock symbol (or 'done' to finish): ").strip().upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not available!")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than 0!")
            continue

    except ValueError:
        print("Please enter a valid number!")
        continue

    portfolio[stock] = portfolio.get(stock, 0) + quantity

    print("Stock added successfully!")


# Display Portfolio Summary

print("\n========== PORTFOLIO SUMMARY ==========")

total_investment = 0

for stock in portfolio:

    quantity = portfolio[stock]
    price = stock_prices[stock]
    investment = quantity * price

    total_investment += investment

    print("\nStock:", stock)
    print("Quantity:", quantity)
    print("Price per share:", price)
    print("Investment:", investment)


print("\nTotal Portfolio Investment: ₹", total_investment)

print("=======================================")


# Save Portfolio to Text File

with open("portfolio.txt", "w", encoding="utf-8") as file:

    file.write("STOCK PORTFOLIO REPORT\n")
    file.write("======================\n\n")

    for stock in portfolio:

        quantity = portfolio[stock]
        price = stock_prices[stock]
        investment = quantity * price

        file.write(f"Stock: {stock}\n")
        file.write(f"Quantity: {quantity}\n")
        file.write(f"Price per share: {price}\n")
        file.write(f"Investment: {investment}\n\n")

    file.write("======================\n")
    file.write(f"Total Portfolio Investment: {total_investment}\n")

print("\nPortfolio saved successfully in portfolio.txt!")
