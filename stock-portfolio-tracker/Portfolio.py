# Stock Portfolio Tracker
import csv
  
def load_csv(filename):
    prices = {}
    with open(filename, "r", newline="", encoding="utf-8") as csv_file:
        csv_reader = csv.DictReader(csv_file)

        for row in csv_reader:
            ticker = row["ticker"].strip().upper()
            prices[ticker] = float(row["price_kes"])


    return prices

prices = load_csv("sample_prices.csv")

print("Stock Portfolio Tracker")
print("Current prices (KES):")
for symbol, price in prices.items():
    print(f" {symbol}: KES {price:,.2f}")
print()

holdings = []

while True:
    symbol = input("Enter stock ticker (or 'done'):").strip().upper()
    if symbol == "DONE":
        break
    if symbol not in prices:
        print(f"Stock not found. Try again.\n")
        continue
    try: 
        qty = int(input(f"Quantity of {symbol}:"))
        buy_price = float(input(f"Buy price per share of {symbol} (KES):"))
        if qty <=0 or buy_price <= 0:
            raise ValueError
    except ValueError:
        print("Please enter a postive quantity and buy price.")
        continue
    holdings.append((symbol, qty, buy_price))

results = []  
total_invested = 0
total_value = 0 

for symbol, qty, buy_price in holdings:
    current_price = prices[symbol]
    invested = buy_price * qty
    value = current_price * qty
    gain_pct = (current_price - buy_price) / buy_price * 100


    total_invested += invested
    total_value += value

    results.append({
        "ticker": symbol,
        "shares":qty,
        "buy_price": buy_price,
        "current_price": current_price,
        "invested": invested,
        "current_value":value,
        "gain_loss_pct": gain_pct,

    })

if total_invested > 0:
    total_gain_pct = (total_value - total_invested) / total_invested * 100
else:
    total_gain_pct =0
print(results)
print(total_invested, total_value, total_gain_pct )