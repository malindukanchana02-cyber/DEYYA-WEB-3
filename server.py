from flask import Flask, request, jsonify
import json, os, datetime

app = Flask(__name__)

def deliver_key(game, customer_wa, method):
    with open('keys.txt') as f:
        keys = [k.strip() for k in f.readlines() if k.strip()]
    if not keys:
        return None
    key = keys[0]
    with open('keys.txt', 'w') as f:
        f.write('\n'.join(keys[1:]))
    order = {"time": str(datetime.datetime.now()), "game": game, "customer": customer_wa, "method": method, "key": key}
    orders = []
    if os.path.exists('orders.json'):
        try:
            orders = json.load(open('orders.json'))
        except:
            orders = []
    orders.append(order)
    json.dump(orders, open('orders.json', 'w'), indent=2)
    return key

@app.route('/confirm_payment', methods=['POST'])
def confirm_payment():
    data = request.json
    key = deliver_key(data.get('game'), data.get('customer_whatsapp'), data.get('method'))
    if not key:
        return jsonify({"error": "Out of stock"})
    return jsonify({"success": True, "key": key})

@app.route('/payhere_notify', methods=['POST'])
def payhere_notify():
    data = request.form.to_dict()
    if data.get('status_code') == '2':
        key = deliver_key(data.get('order_id'), data.get('phone'), "PayHere")
        return "OK"
    return "FAIL"

if __name__ == '__main__':
    app.run(port=5000)
