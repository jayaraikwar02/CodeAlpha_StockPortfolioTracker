
# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 200,
    "AMZN": 220
}

portfolio = {}
total_investment = 0

print("Welcome to Stock Portfolio Tracker!")

while True:

    stock_name = input(
        "Enter stock name (or 'done' to finish): "
    ).upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not available!")
        continue

    quantity = int(input("Enter quantity: "))

    if quantity <= 0:
        print("Quantity must be positive!")
        continue

    portfolio[stock_name] = (
        portfolio.get(stock_name, 0) + quantity
    )

for stock, quantity in portfolio.items():

    price = stock_prices[stock]
    investment = price * quantity

    total_investment += investment

    print(stock, "Quantity:", quantity,
          "Price:", price,
          "Investment:", investment)

print("Total Investment:", total_investment)

with open("portfolio.txt", "w") as file:

    file.write("Stock Portfolio Report\n")

    for stock, quantity in portfolio.items():
        price = stock_prices[stock]
        investment = price * quantity

        file.write(
            f"{stock} | Quantity: {quantity} | "
            f"Price: {price} | Investment: {investment}\n"
        )

    file.write(
        f"\nTotal Investment: {total_investment}"
    )

print("Portfolio saved to portfolio.txt")
