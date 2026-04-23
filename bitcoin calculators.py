"""
Bitcoin Profit Calculator in Indian Rupees (INR)
================================================
Calculates profit/loss from Bitcoin investments with live price fetching.
"""

import urllib.request
import json
from datetime import datetime


def fetch_btc_price_inr():
    """Fetch current Bitcoin price in INR from CoinGecko API."""
    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=inr,usd"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=10) as response:
            data = json.loads(response.read().decode())
            return data["bitcoin"]["inr"], data["bitcoin"]["usd"]
    except Exception as e:
        print(f"  ⚠  Could not fetch live price: {e}")
        return None, None


def format_inr(amount):
    """Format a number in Indian currency style (lakhs/crores)."""
    amount = round(amount, 2)
    if abs(amount) >= 1_00_00_000:
        return f"₹{amount / 1_00_00_000:.2f} Cr"
    elif abs(amount) >= 1_00_000:
        return f"₹{amount / 1_00_000:.2f} L"
    else:
        s = f"{abs(amount):,.2f}"
        sign = "-" if amount < 0 else ""
        return f"{sign}₹{s}"


def print_banner():
    print("\n" + "=" * 58)
    print("   ₿  BITCOIN PROFIT CALCULATOR  |  Indian Rupees (INR)")
    print("=" * 58)


def print_section(title):
    print(f"\n  {'─' * 50}")
    print(f"  {title}")
    print(f"  {'─' * 50}")


def get_float_input(prompt, min_val=0, allow_zero=False):
    while True:
        try:
            val = float(input(f"  {prompt}: ").strip())
            if (allow_zero and val < min_val) or (not allow_zero and val <= min_val):
                print(f"  ❌  Value must be > {min_val}. Try again.")
            else:
                return val
        except ValueError:
            print("  ❌  Please enter a valid number.")


def calculate_profit(buy_price, sell_price, btc_amount, investment_fees=0, selling_fees=0):
    """Core profit calculation logic."""
    total_invested    = (buy_price * btc_amount) + investment_fees
    total_received    = (sell_price * btc_amount) - selling_fees
    gross_profit      = (sell_price - buy_price) * btc_amount
    net_profit        = total_received - total_invested
    roi_pct           = (net_profit / total_invested) * 100 if total_invested else 0
    price_change_pct  = ((sell_price - buy_price) / buy_price) * 100 if buy_price else 0
    breakeven_price   = buy_price + (investment_fees + selling_fees) / btc_amount if btc_amount else buy_price

    return {
        "buy_price":        buy_price,
        "sell_price":       sell_price,
        "btc_amount":       btc_amount,
        "investment_fees":  investment_fees,
        "selling_fees":     selling_fees,
        "total_invested":   total_invested,
        "total_received":   total_received,
        "gross_profit":     gross_profit,
        "net_profit":       net_profit,
        "roi_pct":          roi_pct,
        "price_change_pct": price_change_pct,
        "breakeven_price":  breakeven_price,
    }


def display_results(r):
    emoji = "🚀" if r["net_profit"] > 0 else ("😐" if r["net_profit"] == 0 else "📉")
    status = "PROFIT" if r["net_profit"] > 0 else ("BREAKEVEN" if r["net_profit"] == 0 else "LOSS")

    print_section(f"{emoji}  RESULTS  —  {status}")

    rows = [
        ("Bitcoin Amount",        f"{r['btc_amount']:.8f} BTC"),
        ("Buy Price",             format_inr(r['buy_price'])),
        ("Sell Price",            format_inr(r['sell_price'])),
        ("Price Change",          f"{r['price_change_pct']:+.2f}%"),
        ("─" * 28,                "─" * 18),
        ("Total Invested",        format_inr(r['total_invested'])),
        ("  (incl. buy fees)",    format_inr(r['investment_fees'])),
        ("Total Received",        format_inr(r['total_received'])),
        ("  (after sell fees)",   format_inr(r['selling_fees'])),
        ("─" * 28,                "─" * 18),
        ("Gross Profit",          format_inr(r['gross_profit'])),
        ("Net Profit / Loss",     format_inr(r['net_profit'])),
        ("ROI",                   f"{r['roi_pct']:+.2f}%"),
        ("Breakeven Price",       format_inr(r['breakeven_price'])),
    ]

    for label, value in rows:
        if label.startswith("─"):
            print(f"  {'─'*28}  {'─'*18}")
        else:
            print(f"  {label:<30}  {value:>18}")

    print()


def menu():
    print_banner()

    print("\n  Fetching live Bitcoin price...")
    live_inr, live_usd = fetch_btc_price_inr()
    if live_inr:
        print(f"  ✅  Live BTC Price: {format_inr(live_inr)}  (${live_usd:,})")
    else:
        print("  ℹ  You will need to enter the current price manually.")

    while True:
        print_section("MAIN MENU")
        print("  1. Basic Calculator  (Buy / Sell price + amount)")
        print("  2. Advanced Calculator (includes transaction fees)")
        print("  3. Use Live Price as Sell Price")
        print("  4. Exit")

        choice = input("\n  Enter choice (1–4): ").strip()

        if choice == "1":
            print_section("BASIC CALCULATOR")
            buy   = get_float_input("Buy price per BTC (₹)")
            sell  = get_float_input("Sell price per BTC (₹)")
            amt   = get_float_input("Amount of BTC")
            r = calculate_profit(buy, sell, amt)
            display_results(r)

        elif choice == "2":
            print_section("ADVANCED CALCULATOR")
            buy   = get_float_input("Buy price per BTC (₹)")
            sell  = get_float_input("Sell price per BTC (₹)")
            amt   = get_float_input("Amount of BTC")
            bfee  = get_float_input("Buy transaction fee (₹, enter 0 if none)", allow_zero=True)
            sfee  = get_float_input("Sell transaction fee (₹, enter 0 if none)", allow_zero=True)
            r = calculate_profit(buy, sell, amt, bfee, sfee)
            display_results(r)

        elif choice == "3":
            if not live_inr:
                print("\n  ❌  Live price unavailable. Please try option 1 or 2.")
            else:
                print_section("LIVE PRICE CALCULATOR")
                print(f"  Using live sell price: {format_inr(live_inr)}")
                buy  = get_float_input("Your buy price per BTC (₹)")
                amt  = get_float_input("Amount of BTC you hold")
                bfee = get_float_input("Buy transaction fee (₹, enter 0 if none)", allow_zero=True)
                sfee = get_float_input("Sell transaction fee (₹, enter 0 if none)", allow_zero=True)
                r = calculate_profit(buy, live_inr, amt, bfee, sfee)
                display_results(r)

        elif choice == "4":
            print("\n  👋  Goodbye! Happy trading!\n")
            break
        else:
            print("\n  ❌  Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    menu()