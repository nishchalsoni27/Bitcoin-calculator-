# ₿ Bitcoin Profit Calculator — Indian Rupees (INR)

A simple, zero-dependency command-line tool to calculate your Bitcoin profit or loss in Indian Rupees (₹), with live price fetching and support for transaction fees.

---

## Features

- **Live BTC price** — fetches real-time Bitcoin price in INR and USD via the CoinGecko API (no API key required)
- **3 calculator modes** — Basic, Advanced (with fees), and Live Price mode
- **Indian number formatting** — displays amounts in ₹, Lakhs (L), and Crores (Cr)
- **Full financial breakdown** — gross profit, net profit, ROI %, price change %, and breakeven price
- **Zero dependencies** — uses only Python's built-in `urllib` and `json` modules

---

## Requirements

- Python 3.6 or higher
- Internet connection (only needed for live price fetching)

No third-party libraries are required.

---

## Installation

Clone or download the script:

```bash
git clone https://github.com/your-username/bitcoin-profit-calculator.git
cd bitcoin-profit-calculator
```

Or simply download the file directly:

```bash
curl -O https://raw.githubusercontent.com/your-username/bitcoin-profit-calculator/main/bitcoin_profit_calculator.py
```

---

## Usage

Run the script from your terminal:

```bash
python bitcoin_profit_calculator.py
```

You will see the following menu:

```
==========================================================
   ₿  BITCOIN PROFIT CALCULATOR  |  Indian Rupees (INR)
==========================================================

  Fetching live Bitcoin price...
  ✅  Live BTC Price: ₹68.50 L  ($82,000)

  ──────────────────────────────────────────────────────
  MAIN MENU
  ──────────────────────────────────────────────────────
  1. Basic Calculator  (Buy / Sell price + amount)
  2. Advanced Calculator (includes transaction fees)
  3. Use Live Price as Sell Price
  4. Exit
```

---

## Calculator Modes

### 1. Basic Calculator
Enter your buy price, sell price, and BTC amount. Best for quick profit/loss checks.

**Inputs:**
- Buy price per BTC (₹)
- Sell price per BTC (₹)
- Amount of BTC

### 2. Advanced Calculator
Same as Basic, but also accounts for transaction/exchange fees on both buy and sell sides.

**Inputs:**
- Buy price per BTC (₹)
- Sell price per BTC (₹)
- Amount of BTC
- Buy transaction fee (₹)
- Sell transaction fee (₹)

### 3. Use Live Price as Sell Price
Automatically uses the fetched live BTC price as the sell price. Useful for checking your current unrealised profit.

**Inputs:**
- Your original buy price per BTC (₹)
- Amount of BTC you hold
- Buy and sell transaction fees (optional)

---

## Sample Output

```
  ──────────────────────────────────────────────────────
  🚀  RESULTS  —  PROFIT
  ──────────────────────────────────────────────────────
  Bitcoin Amount                       0.10000000 BTC
  Buy Price                              ₹55,00,000.00
  Sell Price                             ₹68,50,000.00
  Price Change                                 +24.55%
  ────────────────────────────────────────────────────
  Total Invested                          ₹5,50,500.00
    (incl. buy fees)                          ₹500.00
  Total Received                          ₹6,84,750.00
    (after sell fees)                         ₹750.00
  ────────────────────────────────────────────────────
  Gross Profit                            ₹1,35,000.00
  Net Profit / Loss                       ₹1,33,750.00
  ROI                                          +24.29%
  Breakeven Price                        ₹55,12,500.00
```

---

## How It Works

| Function | Description |
|---|---|
| `fetch_btc_price_inr()` | Calls CoinGecko API to get live BTC price in INR and USD |
| `calculate_profit()` | Core logic: computes gross profit, net profit, ROI, breakeven |
| `format_inr()` | Formats numbers in Indian style (₹, Lakhs, Crores) |
| `display_results()` | Prints a formatted results table to the terminal |
| `menu()` | Handles user interaction and mode selection |

---

## Formulas Used

```
Total Invested   = (Buy Price × BTC Amount) + Buy Fee
Total Received   = (Sell Price × BTC Amount) − Sell Fee
Gross Profit     = (Sell Price − Buy Price) × BTC Amount
Net Profit       = Total Received − Total Invested
ROI (%)          = (Net Profit / Total Invested) × 100
Breakeven Price  = Buy Price + (Buy Fee + Sell Fee) / BTC Amount
```

---

## Notes

- This tool is for **educational and informational purposes only** and does not constitute financial advice.
- Live price data is sourced from the [CoinGecko Public API](https://www.coingecko.com/en/api). If the API is unavailable, you can still use modes 1 and 2 by entering prices manually.
- Transaction fees vary by exchange (e.g., WazirX, CoinDCX, ZebPay). Check your platform for exact fee percentages.

---

## License

MIT License — free to use, modify, and distribute.
