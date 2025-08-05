from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory inventory store (as a dictionary)
inventory = {
    1: {"name": "Wireless Mouse", "quantity": 10, "price": 19.99},
    2: {"name": "Keyboard", "quantity": 5, "price": 29.99},
    3: {"name": "Monitor", "quantity": 2, "price": 149.99},
}
@app.route('/')
def home():
    return render_template('index.html', inventory=inventory)

@app.route('/add', methods=['POST'])
def add_item():
    name = request.form.get('name')
    quantity = request.form.get('quantity')
    price = request.form.get('price')

    if name and quantity and price:
        item_id = len(inventory) + 1
        inventory[item_id] = {
            'name': name,
            'quantity': int(quantity),
            'price': float(price)
        }

    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True, port=3000)
