"""Stock Portfolio Tracker.

A beginner-friendly command-line program that lets a user pick stocks from a
predefined price dictionary, enter quantities, view the total investment value,
and optionally save the summary to a .txt or .csv file.
"""

# Step 1: Hardcoded dictionary of available stock symbols and their prices (USD)
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190,
}


def display_available_stocks(prices):
    """Print the welcome banner and all available stocks with their prices."""
    print("===== STOCK PORTFOLIO TRACKER =====\n")
    print("Available Stocks:")
    for symbol, price in prices.items():
        # :<5 left-aligns the stock symbol in a 5-character column
        print(f"{symbol:<5} - ${price}")
    print()


def get_positive_integer(prompt):
    """Ask the user for a whole number greater than 0 and validate the input."""
    while True:
        user_input = input(prompt).strip()
        try:
            value = int(user_input)
            if value <= 0:
                print("Please enter a positive whole number greater than 0.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a whole number (for example: 3).")


def get_valid_stock_symbol(prices):
    """Ask the user for a stock symbol until they enter one from prices."""
    while True:
        symbol = input("Enter stock symbol: ").strip().upper()
        if symbol in prices:
            return symbol
        print(f"'{symbol}' is not available. Choose from: {', '.join(prices.keys())}")


def build_portfolio_rows(portfolio, prices):
    """Calculate each stock's investment value and the overall portfolio total."""
    rows = []
    total_investment = 0

    for symbol, quantity in portfolio.items():
        price = prices[symbol]
        investment = price * quantity
        total_investment += investment
        rows.append({
            "symbol": symbol,
            "price": price,
            "quantity": quantity,
            "investment": investment,
        })

    return rows, total_investment


def format_summary_text(rows, total_investment):
    """Create a neatly formatted summary string for display and .txt saving."""
    lines = [
        "===== PORTFOLIO SUMMARY =====",
        "",
        f"{'Stock':<8} {'Price':<8} {'Quantity':<11} {'Investment'}",
    ]
    for row in rows:
        lines.append(
            f"{row['symbol']:<8} ${row['price']:<7} {row['quantity']:<11} ${row['investment']}"
        )
    lines.append("")
    lines.append(f"Total Investment: ${total_investment}")
    return "\n".join(lines)


def save_portfolio(rows, total_investment, file_format):
    """Save the portfolio details to either a .txt or .csv file."""
    filename = f"portfolio.{file_format}"
    try:
        with open(filename, "w", encoding="utf-8") as file:
            if file_format == "csv":
                file.write("Stock,Price,Quantity,Investment\n")
                for row in rows:
                    file.write(
                        f"{row['symbol']},{row['price']},{row['quantity']},{row['investment']}\n"
                    )
                file.write(f"Total,,,{total_investment}\n")
            else:
                file.write(format_summary_text(rows, total_investment) + "\n")
        print("Portfolio saved successfully!")
        print(f"Saved file: {filename}")
    except OSError as error:
        print(f"Could not save the portfolio file: {error}")


def ask_to_save(rows, total_investment):
    """Ask whether the user wants to save the portfolio and in which format."""
    while True:
        choice = input("Do you want to save the portfolio? (yes/no): ").strip().lower()
        if choice in ("yes", "y"):
            while True:
                file_format = input("Save as 'txt' or 'csv'? (default txt): ").strip().lower()
                if file_format == "":
                    file_format = "txt"
                if file_format in ("txt", "csv"):
                    save_portfolio(rows, total_investment, file_format)
                    return
                print("Please enter 'txt' or 'csv'.")
        elif choice in ("no", "n"):
            print("Portfolio was not saved.")
            return
        else:
            print("Please answer with 'yes' or 'no'.")


def main():
    """Run the Stock Portfolio Tracker workflow."""
    display_available_stocks(stock_prices)

    # Ask how many stock entries the user wants to add
    num_stocks = get_positive_integer("Enter number of stocks: ")
    print()

    # Collect stock symbols and quantities in a dictionary
    portfolio = {}
    for _ in range(num_stocks):
        symbol = get_valid_stock_symbol(stock_prices)
        quantity = get_positive_integer("Enter quantity: ")
        # If the same stock is entered twice, add the quantities together
        portfolio[symbol] = portfolio.get(symbol, 0) + quantity
        print()

    # Calculate individual and total investments, then print the summary
    rows, total_investment = build_portfolio_rows(portfolio, stock_prices)
    print(format_summary_text(rows, total_investment))
    print()

    # Optionally save the portfolio to a file
    ask_to_save(rows, total_investment)


if __name__ == "__main__":
    main()
