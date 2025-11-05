import sys
import requests
try:
    if len(sys.argv) != 2:
        sys.exit("Missing command-line argument")
    elif sys.argv[1].isalpha():
        sys.exit("Missing command-line argument")
    else:
        o = requests.get("https://api.coindesk.com/v1/bpi/currentprice.json")
        info = o.join()
        x = info["bpi"]["USD"]["rate_float"]
        total = (float(x) * float(sys.argv[1]))
        print(f"${total:,.4f}")
except requests.RequestException:
    pass

#https://rest.coincap.io/v3/assets/bitcoin?apiKey=YourApiKey