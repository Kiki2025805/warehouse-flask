from flask import Flask, render_template, request, redirect

app = Flask(__name__)

HISTORY_FILE = "history.txt"

try:
    with open(HISTORY_FILE, "r") as f:
        history = f.read().splitlines()
except:
    history = []

stock = 120
balance = 4850


def save_history():
    with open(HISTORY_FILE, "w") as f:
        for item in history:
            f.write(item + "\n")


@app.route("/")
def home():
    return render_template("index.html", stock=stock, balance=balance)


@app.route("/purchase/", methods=["GET", "POST"])
def purchase():
    global stock, balance, history

    if request.method == "POST":
        product_name = request.form.get("product_name")
        unit_price = request.form.get("unit_price")
        pieces = request.form.get("pieces")

        if not product_name or not unit_price or not pieces:
            return "Error: please fill in all fields."

        try:
            unit_price = float(unit_price)
            pieces = int(pieces)
        except ValueError:
            return "Error: unit price and pieces must be numbers."

        stock += pieces
        balance -= unit_price * pieces

        history.append(f"Purchase: {product_name}, price={unit_price}, pieces={pieces}")
        save_history()

        return redirect("/")

    return render_template("purchase.html")


@app.route("/sale/", methods=["GET", "POST"])
def sale():
    global stock, balance, history

    if request.method == "POST":
        product_name = request.form.get("product_name")
        unit_price = request.form.get("unit_price")
        pieces = request.form.get("pieces")

        if not product_name or not unit_price or not pieces:
            return "Error: please fill in all fields."

        try:
            unit_price = float(unit_price)
            pieces = int(pieces)
        except ValueError:
            return "Error: unit price and pieces must be numbers."

        if pieces > stock:
            return "Error: not enough stock."

        stock -= pieces
        balance += unit_price * pieces

        history.append(f"Sale: {product_name}, price={unit_price}, pieces={pieces}")
        save_history()

        return redirect("/")

    return render_template("sale.html")


@app.route("/balance/", methods=["GET", "POST"])
def balance_change():
    global balance, history

    if request.method == "POST":
        operation_type = request.form.get("operation_type")
        amount = request.form.get("amount")

        if not operation_type or not amount:
            return "Error: please fill in all fields."

        try:
            amount = float(amount)
        except ValueError:
            return "Error: amount must be a number."

        if amount <= 0:
            return "Error: amount must be greater than 0."

        if operation_type == "add":
            balance += amount
        elif operation_type == "subtract":
            balance -= amount
        else:
            return "Error: invalid operation."

        history.append(f"Balance change: {operation_type}, amount={amount}")
        save_history()

        return redirect("/")

    return render_template("balance.html")


@app.route("/history/")
@app.route("/history/<int:line_from>/<int:line_to>/")
def show_history(line_from=None, line_to=None):
    if line_from is None or line_to is None:
        selected_history = history
    else:
        selected_history = history[line_from - 1:line_to]

    return render_template("history.html", history=selected_history)


if __name__ == "__main__":
    app.run(debug=True)
