# 📈 Stock Portfolio Tracker

A clean, beginner-friendly Python command-line application that helps users build a simple stock portfolio using predefined stock prices, calculate individual and total investment values, and optionally save the portfolio summary to a `.txt` or `.csv` file.

---

## 📋 Table of Contents

- [Project Overview](#-project-overview)
- [Key Features](#-key-features)
- [Technologies Used](#-technologies-used)
- [Available Stock Symbols and Prices](#-available-stock-symbols-and-prices)
- [Project Architecture and Workflow](#-project-architecture-and-workflow)
- [Project Folder Structure](#-project-folder-structure)
- [Installation and Setup Instructions](#-installation-and-setup-instructions)
- [How to Run the Project in VS Code](#-how-to-run-the-project-in-vs-code)
- [Sample Input and Output](#-sample-input-and-output)
- [Python Concepts Used](#-python-concepts-used)
- [Future Enhancements](#-future-enhancements)
- [Disclaimer](#-disclaimer)
- [Author](#-author)

---

## 🔍 Project Overview

**Stock Portfolio Tracker** is a console-based Python project designed for learning core programming fundamentals. The program displays a list of predefined stocks and their prices, asks the user how many stock entries they want to add, validates every stock symbol and share quantity, computes each holding's investment value (`Price × Quantity`) along with the overall portfolio total, and prints a formatted summary table. Users can also export their summary to a plain-text (`portfolio.txt`) or comma-separated (`portfolio.csv`) file.

---

## ✨ Key Features

- **Predefined Stock Catalog**: Uses a built-in Python dictionary (`stock_prices`) with 5 popular stock symbols and fixed USD prices.
- **Case-Insensitive Symbol Lookup**: Automatically trims extra spaces and converts symbols to uppercase (e.g., `aapl` is accepted as `AAPL`).
- **Duplicate Stock Aggregation**: If the same stock symbol is entered multiple times during a session, quantities are combined automatically using `portfolio.get(symbol, 0) + quantity`.
- **Input & Error Validation**:
  - Rejects non-numeric inputs, zero, and negative numbers for stock counts and share quantities.
  - Re-prompts when an unknown stock symbol is entered and lists the valid options.
  - Validates save responses (`yes`/`y` or `no`/`n`) and file format choices (`txt` or `csv`).
- **Formatted Portfolio Summary**: Displays an aligned table showing `Stock`, `Price`, `Quantity`, `Investment`, and `Total Investment`.
- **File Export (`.txt` & `.csv`)**: Saves the portfolio summary to `portfolio.txt` (default) or `portfolio.csv`, with `OSError` handling for safe file writing.
- **Zero External Dependencies**: Runs purely with Python's built-in standard features—no third-party packages or API keys required.

---

## 🛠️ Technologies Used

| Technology | Purpose |
| :--- | :--- |
| **Python 3** | Core programming language (uses built-in functions and standard file I/O only) |
| **Visual Studio Code (VS Code)** | Recommended code editor and integrated terminal environment |
| **TXT / CSV File Output** | Local persistence of generated portfolio reports (`portfolio.txt` / `portfolio.csv`) |

---

## 💹 Available Stock Symbols and Prices

The application uses the following hardcoded `stock_prices` dictionary in `stock_portfolio_tracker.py`:

| Stock Symbol | Price (USD) |
| :--- | :--- |
| `AAPL` | `$180` |
| `TSLA` | `$250` |
| `GOOGL` | `$140` |
| `MSFT` | `$420` |
| `AMZN` | `$190` |

---

## 🏗️ Project Architecture and Workflow

The codebase is organized into small, single-purpose functions inside `stock_portfolio_tracker.py`:

| Function | Responsibility |
| :--- | :--- |
| `display_available_stocks(prices)` | Prints the welcome header and lists all available stock symbols and prices. |
| `get_positive_integer(prompt)` | Prompts for and validates a positive integer (`> 0`), catching `ValueError` for non-integer input. |
| `get_valid_stock_symbol(prices)` | Prompts for a stock symbol, normalizes it with `.strip().upper()`, and verifies it exists in `prices`. |
| `build_portfolio_rows(portfolio, prices)` | Computes each stock's `investment = price * quantity` and sums `total_investment`. |
| `format_summary_text(rows, total_investment)` | Formats the portfolio summary table as a clean multi-line string. |
| `save_portfolio(rows, total_investment, file_format)` | Writes the portfolio report to `portfolio.txt` or `portfolio.csv` with UTF-8 encoding and `OSError` handling. |
| `ask_to_save(rows, total_investment)` | Prompts the user whether to save (`yes`/`no`) and which format to use (`txt`/`csv`, defaulting to `txt`). |
| `main()` | Orchestrates the full end-to-end execution workflow. |

### Application Workflow

```text
Start Program
   │
   ▼
Display Welcome Banner & Available Stocks
   │
   ▼
Prompt for Number of Stock Entries (validated > 0)
   │
   ▼
Loop for Each Entry:
   ├─► Validate Stock Symbol (must exist in stock_prices)
   └─► Validate Quantity (positive integer > 0) & Aggregate in portfolio dict
   │
   ▼
Calculate Individual Investments & Total Portfolio Value
   │
   ▼
Print Formatted Portfolio Summary
   │
   ▼
Ask to Save Portfolio? (yes/no)
   ├─► Yes ─► Choose Format (txt / csv, default txt) ─► Save File ─► End
   └─► No  ────────────────────────────────────────────────────────► End
```

---

## 📁 Project Folder Structure

```text
Stock portfolio tracker/
├── stock_portfolio_tracker.py   # Main Python application script
└── README.md                    # Project documentation
```

> **Note:** When you choose to save a portfolio at the end of a run, the program creates `portfolio.txt` or `portfolio.csv` inside this directory.

---

## ⚙️ Installation and Setup Instructions

### Prerequisites

- **Python 3.x** installed on your system (tested with Python 3.15.2)
- No external libraries or `pip install` steps are needed

### Setup Steps

1. **Clone or download** this repository to your local machine:
   ```bash
   git clone <repository-url>
   cd "Stock portfolio tracker"
   ```
   *(If you already have the project folder locally, simply navigate into it.)*

2. **Verify Python is available** in your terminal:
   ```bash
   python --version
   ```
   > **Windows Note:** If `python` triggers a Windows Store alias error on your machine, use the direct path to your installed Python interpreter, for example in PowerShell:
   > ```powershell
   > & "C:\Users\chbhu\AppData\Local\Python\bin\python.exe" --version
   > ```

3. **Run the application**:

   - **Standard command (macOS / Linux / Windows with Python on `PATH`):**
     ```bash
     python stock_portfolio_tracker.py
     ```
   - **Windows PowerShell (using the local Python installation path):**
     ```powershell
     & "C:\Users\chbhu\AppData\Local\Python\bin\python.exe" stock_portfolio_tracker.py
     ```
   - **Windows Command Prompt (`cmd`):**
     ```bat
     "C:\Users\chbhu\AppData\Local\Python\bin\python.exe" stock_portfolio_tracker.py
     ```

---

## 💻 How to Run the Project in VS Code

1. Open **Visual Studio Code**.
2. Go to **File → Open Folder...** and select the `Stock portfolio tracker` folder.
3. Open `stock_portfolio_tracker.py` from the Explorer sidebar.
4. Ensure the **Python** extension (by Microsoft) is installed.
5. Select your Python interpreter via `Ctrl+Shift+P` → **Python: Select Interpreter** (on Windows, select your installed Python path such as `C:\Users\chbhu\AppData\Local\Python\bin\python.exe` if needed).
6. Run the script using either method:
   - Click the **Run Python File (▶)** button in the top-right corner of the editor, **or**
   - Open the integrated terminal (`Ctrl+~`) and run:
     ```powershell
     & "C:\Users\chbhu\AppData\Local\Python\bin\python.exe" stock_portfolio_tracker.py
     ```
7. Type your inputs directly in the **Terminal** panel at the bottom when prompted.

---

## 🖥️ Sample Input and Output

### Terminal Session Example

```text
===== STOCK PORTFOLIO TRACKER =====

Available Stocks:
AAPL  - $180
TSLA  - $250
GOOGL - $140
MSFT  - $420
AMZN  - $190

Enter number of stocks: 2

Enter stock symbol: AAPL
Enter quantity: 2

Enter stock symbol: AMZN
Enter quantity: 2

===== PORTFOLIO SUMMARY =====

Stock    Price    Quantity    Investment
AAPL     $180     2           $360
AMZN     $190     2           $380

Total Investment: $740

Do you want to save the portfolio? (yes/no): yes
Save as 'txt' or 'csv'? (default txt): txt
Portfolio saved successfully!
Saved file: portfolio.txt
```

### Generated `portfolio.txt` Output

```text
===== PORTFOLIO SUMMARY =====

Stock    Price    Quantity    Investment
AAPL     $180     2           $360
AMZN     $190     2           $380

Total Investment: $740
```

### Generated `portfolio.csv` Output (when `csv` is selected)

```csv
Stock,Price,Quantity,Investment
AAPL,180,2,360
AMZN,190,2,380
Total,,,740
```

---

## 🧠 Python Concepts Used

| Concept | How It Is Used in This Project |
| :--- | :--- |
| **Dictionaries (`dict`)** | `stock_prices` stores predefined ticker-to-price pairs; `portfolio` maps user-selected tickers to accumulated quantities. |
| **Functions (`def`)** | Breaks the program into clean, reusable units (`get_positive_integer`, `build_portfolio_rows`, `save_portfolio`, etc.). |
| **Input & Output (`input()`, `print()`)** | Collects user entries interactively and displays formatted tables with Python f-strings (`:<5`, `:<8`, `:<11`). |
| **Loops (`for`, `while`)** | `for` loops iterate through stocks and rows; `while True` loops re-prompt until valid input is entered. |
| **Conditionals (`if` / `elif` / `else`)** | Validates stock membership (`symbol in prices`), positive integers (`value <= 0`), and save format choices. |
| **Basic Arithmetic** | Computes per-stock `investment = price * quantity` and sums `total_investment += investment`. |
| **File Handling (`with open(...)`)** | Writes UTF-8 `.txt` or `.csv` files safely using context managers. |
| **Exception Handling (`try` / `except`)** | Catches `ValueError` for invalid numeric entries and `OSError` if writing to disk fails. |

---

## 🚀 Future Enhancements

Possible next steps to expand this project:

- Fetch real-time stock prices using a market data API (e.g., `yfinance` or Alpha Vantage).
- Allow users to add custom stock symbols and prices interactively.
- Support fractional share quantities (`float`) instead of integers only.
- Add timestamps or custom filenames when saving multiple portfolio snapshots.
- Load an existing `portfolio.csv` or `portfolio.txt` file to view or update past holdings.
- Build a graphical user interface (GUI) with `tkinter` or a web dashboard with Flask/Streamlit.

---

## ⚠️ Disclaimer

This project uses **hardcoded, static stock prices** strictly for educational and demonstration purposes. It does not connect to live financial markets and should not be used for real trading or investment decisions.

---

## 👤 Author

- **Name:** *[Add your name here]*
- **GitHub:** *[Add your GitHub profile link here]*
- **LinkedIn / Email:** *[Add your contact link here]*
