#90th github project -->Currency Converter
print('----------Currency Converter----------')
import requests


def get_rates(base):
    url = f"https://open.er-api.com/v6/latest/{base}"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()
    if data.get("result") != "success":
        return None
    return data.get("rates", {})


def main():
    print("CURRENCY CONVERTER")

    try:
        amount = float(input("Amount: "))
    except ValueError:
        print("Enter a valid number.")
        return

    from_curr = input("From currency (e.g., USD): ").strip().upper()
    to_curr = input("To currency (e.g., EUR, INR): ").strip().upper()

    try:
        rates = get_rates(from_curr)
    except requests.exceptions.RequestException as e:
        print(f"Error fetching rates: {e}")
        return

    if not rates or to_curr not in rates:
        print("Invalid currency code.")
        return

    result = amount * rates[to_curr]
    print(f"\n{amount:,.2f} {from_curr} = {result:,.2f} {to_curr}")


main()