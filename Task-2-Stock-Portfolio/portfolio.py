
import csv
from datetime import datetime


def calculate_portfolio():
    portfolio = []

    print("\n===== STOCK PORTFOLIO TRACKER =====")
    print("Enter your stock investment details.\n")

    while True:
        ticker = input("Enter stock ticker (or 'done' to finish): ").strip().upper()

        if ticker == "DONE":
            break

        if not ticker:
            print("Ticker cannot be empty.")
            continue

        try:
            buy_price = float(input("Enter buying price: "))
            quantity = int(input("Enter number of shares: "))
            current_price = float(input("Enter current market price: "))

            if buy_price <= 0 or current_price < 0 or quantity <= 0:
                print("Please enter valid positive values.")
                continue

            investment = buy_price * quantity
            current_value = current_price * quantity
            profit_loss = current_value - investment
            percentage = (profit_loss / investment) * 100

            portfolio.append({
                "Ticker": ticker,
                "Buy Price": buy_price,
                "Quantity": quantity,
                "Current Price": current_price,
                "Investment": investment,
                "Current Value": current_value,
                "Profit/Loss": profit_loss,
                "Gain/Loss %": percentage
            })

            print(f"{ticker} added successfully!\n")

        except ValueError:
            print("Invalid input! Enter numeric values.\n")

    if not portfolio:
        print("No stock records entered.")
        return

    total_investment = sum(stock["Investment"] for stock in portfolio)
    total_value = sum(stock["Current Value"] for stock in portfolio)
    total_profit = total_value - total_investment

    print("\n========== PORTFOLIO SUMMARY ==========")

    for stock in portfolio:
        print(f"\nStock: {stock['Ticker']}")
        print(f"Investment: Rs.{stock['Investment']:.2f}")
        print(f"Current Value: Rs.{stock['Current Value']:.2f}")
        print(f"Profit/Loss: Rs.{stock['Profit/Loss']:.2f}")
        print(f"Gain/Loss: {stock['Gain/Loss %']:.2f}%")

    print("\n========== TOTAL SUMMARY ==========")
    print(f"Total Investment: Rs.{total_investment:.2f}")
    print(f"Current Portfolio Value: Rs.{total_value:.2f}")
    print(f"Total Profit/Loss: Rs.{total_profit:.2f}")

    total_percentage = (total_profit / total_investment) * 100
    print(f"Overall Return: {total_percentage:.2f}%")

    # Save portfolio to CSV
    filename = "portfolio_summary.csv"

    with open(filename, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=portfolio[0].keys())
        writer.writeheader()
        writer.writerows(portfolio)

    print(f"\nPortfolio saved successfully to {filename}!")
    print("Report Date:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))


if __name__ == "__main__":
    calculate_portfolio()
