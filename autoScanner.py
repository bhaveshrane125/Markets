import pandas as pd
import yfinance as yf
from datetime import datetime
import pickle
import matplotlib.pyplot as plt
import requests

cookie = '''_ga=GA1.1.2028336862.1725176799; nsit=eI8Cdc2fWydY7MyqdOCQz1fR; AKA_A2=A; _abck=0354ABBDF6CE002A0EC1CF45348E4F0E~0~YAAQgbYRYIJaSqORAQAAHmTlswz3Lx86uxAbGSLo+csZORNCtR8QWCsy5U/s+jQBOc3N+TVCy31r2swbD8ZTxqA2yIAx75wvtsVB7gqPNQ1i/7bG8EaV8/Vzxp+Yql+gEkubac54mzTjO5/khD4A1+dPPzFnZ+uO6OyjtpQitcggKus1RdwgtfAPO64ILATMlmv4ltAwq/N0yCOED5LVjXb8ZNxCt5wMelhBgx1yxn8RB8aqoDbuc81jUH48C94OpF1yLnytj/FwV/1GVYtwN/Xe3CwHuj1IPWgXnPGQ1Rfj7dRqKTAq92aRYJDEdLvreHrFUnkaI/ZcqqrygR28WcA2iCNMNmDhsnZmVicgWlldRMNZUJBw5dsLEBOVkyt/Uj3WBvXoAI5Z7xMKbxG77sP3ambOpgRRatU=~-1~-1~-1; defaultLang=en; ak_bmsc=A547081878FB4503755D4CF28CF79446~000000000000000000000000000000~YAAQgbYRYOteSqORAQAAo8flsxjFPjqY+4R/3C2guLaQZjXHkloGPrqFRNISPqwJ+i0n9gXnDNDGl2RTbBmMRUMohntPQh5sFtzpgVHU2OD67wiLTf7yJzN8fzDp2Z4cWBPbuxmUL7WF433NxjZWnIuPliGIgG2UYPKF4L5+TTkr2Woc+eBo9Z+g8trYIN79NbonkuH/B9sUVyU34O4qO/nDEgFqbK+z9dN+Zq7VTB+X++6kJD7Do/MW3IkwKZ6PohbAzpunGeOw4+4wbbTjbbmzPg2PkWpeqUlApyzZnyt8oQVWQ1Ww28RwW+LZqp2QZw6KCbx8pyVOlxC60NufMikatnQ1kM1RJwhT0C+vmRrJT0rsanS05Rc55V05Ucg1XBDsVOd7dVtzGJS9cRE92811qUyKd4oudUxEJaDvejoXlzWWQZeS83vm8WYy/Y56D9UgFe6mYMpo94wJKvRV8A==; nseappid=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJhcGkubnNlIiwiYXVkIjoiYXBpLm5zZSIsImlhdCI6MTcyNTMwMDEzNywiZXhwIjoxNzI1MzA3MzM3fQ.dPrSvE78oMytn2OP923TwyVxTL1FIvLHjNoP70fyVLM; _ga_87M7PJ3R97=GS1.1.1725300048.6.1.1725300156.43.0.0; bm_sz=696562CA76D014E49C9E1771943A0A4D~YAAQgbYRYGR4SqORAQAA75bosxgmxAO6YWQ3R1I39SNTOdMriPTgSEQtHjSjmUnRreWVUi/rU97TqGRXGi6f5ujFUmzsWBXgDUj0BKuAedWe1eb/ZsMgbxivSwgEhvMAy3Uw+LYa+GiZyuVcqS2VrI4AzAqCUQXd+ldt3EOW+eHNNxWWwkiJswBtOW5aCkdBnM2xb0O4oCLBSOeFKlba8AW4jrxTSwFrjsI0tRefyabcZasjFCfo6HoPY4AqwAImPAeFNtUhTDHxV1mbMRG8WBpZ1ptxVSl88Ji+grKN/tWOzqKlS9RLzPqi8/TnRlBiBSoWQpJpzjSYA+UIjqH6mBRiSQEU1qUOAd/jobmxk4dsSJe2zXm/op2qsXdkx/xnjAKI4mVwU3nCE+C1FyacJJojvdCxO8/mEgObVrM9x7qeEVtIqQ==~3229254~3293744; RT="z=1&dm=nseindia.com&si=2ad4f8c4-d70e-476f-9922-dffecc85f032&ss=m0lb5lsi&sl=0&se=8c&tt=0&bcn=%2F%2F684d0d47.akstat.io%2F"; bm_sv=3448A47A5A81D447E91423058FBD04F2~YAAQgbYRYKubSqORAQAAMJTssxhHV/qXrvctL0DXGKkylnjYcQqkVtHCkM3sa1djWa477Wzpx9mb0YJ1j2ihc3Eu0NIQE1ry2McRprxzuWw5ALLywVTKlhj210F0crvHNN7BG08QtJu8D/BP+proVhoA7vMktxQHI5fU0jjp1b+RrTTorUy4ZYYW0fBkogCRYQubG5wEqDVaYhOSoqvFf4UTH7hZFZKThlUTgLrMF18l3eMGqn98EpL0C9ValmPT3kC2~1'''
response = requests.get("https://www.nseindia.com/api/market-data-pre-open?key=NIFTY",headers={"Cookie":cookie, "Priority":"u=0, i" , "User-Agent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36"})
data = response.json()


stock_codes = []
price_data = dict()
for i in data['data']:
    x = i['metadata']['symbol'] + ".NS"
    final_price = i['detail']['preOpenMarket']['finalPrice']
    price_data[x] = final_price
    stock_codes.append(x)

print(stock_codes)

tickers = yf.Tickers(stock_codes)
stock_data = tickers.download(period="1mo",interval="1d",group_by=tickers)
screened = []
for stock in stock_codes:
    prev_high = stock_data[stock].iloc[-2]['High']
    if prev_high<price_data[stock]:
        screened.append(stock)






        
cap = 100000/len(screened)
lev = 5
print()
print(f"Number of stocks screened: {len(screened)}")
print()
for stock in screened:
    stop = price_data[stock]*(1+2/100)
    qty = int((cap*lev)/price_data[stock])
    print(f"{stock} --------{qty}---------{stop}")
print()
print(100000/len(screened))

