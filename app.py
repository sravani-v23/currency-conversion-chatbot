from flask import Flask, request, jsonify
import requests
import os
app  = Flask(__name__)
@app.route("/", methods=["GET"])
def home():
    return "Currency bot webhook is running!"

@app.route("/webhook", methods=["POST"])
def index():
    data =request.get_json()
    source_currency = data['queryResult']['parameters']['unit-currency'][0]['currency']
    amount = data['queryResult']['parameters']['unit-currency'][0]['amount']
    target_currency = data['queryResult']['parameters']['currency-name'][0]


    # print(source_currency)
    # print(amount)
    # print(target_currency)

    tot = fetch_conversion_factor(source_currency, target_currency, amount)

    response = {
        'fulfillmentText':"{} {} is {} {}".format(amount,source_currency, tot,target_currency)
    }

    return jsonify(response)

def fetch_conversion_factor(source_currency, target_currency,amount):
    url = "https://api.freecurrencyapi.com/v1/latest?apikey=fca_live_vEJe8slzJMrX70FnXBtv7a4zwtU5bF8GTRpllfp2"
    source_currency = source_currency.upper()
    target_currency = target_currency.upper()
    response = requests.get(url)
    response = response.json()["data"]

    source_rate = response[source_currency]
    target_rate = response[target_currency]

    rate = target_rate/source_rate
    total = amount*rate
    return round(total,2)
if __name__=="__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
    #app.run(debug=True)
