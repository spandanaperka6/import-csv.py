import csv


def calculate_portfolio():
    # 1. Hardcoded dictionary of stock prices
    stock_prices = {
        "AAPL": 180.00,
        "TSLA": 250.00,
        "GOOG": 150.00,
        "MSFT": 400.00,
        "AMZN": 175.00,
    }

    portfolio = {}
    total_investment = 0.0

    print("--- Welcome to the Stock Portfolio Tracker ---")
    print(f"Available stocks in system: {', '.join(stock_prices.keys())}\n")

    # 2. User Input loop
    while True:
        stock = input("Enter stock symbol (or type 'done' to finish): ").upper()
        if stock == "DONE":
            break

        if stock not in stock_prices:
            print(
                f"Sorry, '{stock}' is not in our system. Please try a valid stock."
            )
            continue

        try:
            quantity = int(input(f"Enter quantity for {stock}: "))
            if quantity <= 0:
                print("Quantity must be greater than 0.")
                continue
        except ValueError:
            print("Invalid input. Please enter a whole number for quantity.")
            continue

        # Add or update the stock quantity in the portfolio
        portfolio[stock] = portfolio.get(stock, 0) + quantity

    if not portfolio:
        print("\nNo stocks added. Exiting program.")
        return

    # 3. Calculate and Display Results
    print("\n" + "=" * 40)
    print(f"{'Stock':<10}{'Quantity':<10}{'Price':<10}{'Total Value':<10}")
    print("-" * 40)

    portfolio_details = []
    for stock, qty in portfolio.items():
        price = stock_prices[stock]
        stock_total = qty * price
        total_investment += stock_total
        portfolio_details.append([stock, qty, price, stock_total])
        print(f"{stock:<10}{qty:<10}${price:<9.2f}${stock_total:<9.2f}")

    print("-" * 40)
    print(f"Total Portfolio Value: ${total_investment:,.2f}")
    print("=" * 40 + "\n")

    # 4. File Handling (Optional Save)
    save_choice = (
        input("Would you like to save this report? (txt/csv/no): ")
        .strip()
        .lower()
    )

    if save_choice == "txt":
        with open("portfolio_report.txt", "w") as f:
            f.write("STOCK PORTFOLIO REPORT\n")
            f.write("=" * 40 + "\n")
            f.write(
                f"{'Stock':<10}{'Quantity':<10}{'Price':<10}{'Total Value':<10}\n"
            )
            f.write("-" * 40 + "\n")
            for item in portfolio_details:
                f.write(
                    f"{item[0]:<10}{item[1]:<10}${item[2]:<9.2f}${item[3]:<9.2f}\n"
                )
            f.write("-" * 40 + "\n")
            f.write(f"Total Portfolio Value: ${total_investment:,.2f}\n")
        print("Report successfully saved to 'portfolio_report.txt'!")

    elif save_choice == "csv":
        with open(
            "portfolio_report.csv", "w", newline=""
        ) as f:  # newline='' prevents extra blank lines in Windows
            writer = csv.writer(f)
            writer.writerow(["Stock", "Quantity", "Price", "Total Value"])
            for item in portfolio_details:
                writer.writerow(item)
            writer.writerow([])  # Blank row for spacing
            writer.writerow(["Total Portfolio Value", "", "", total_investment])
        print("Report successfully saved to 'portfolio_report.csv'!")

    else:
        print("Report not saved. Thank you for using the tracker!")


# Run the program
if __name__ == "__main__":
    calculate_portfolio()