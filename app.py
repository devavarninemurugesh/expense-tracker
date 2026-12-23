
from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)

# Store expenses temporarily
expenses = []

# Main application page
@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        title = request.form.get("title")
        amount = request.form.get("amount")
        category = request.form.get("category")

        if title and amount and category:
            try:
                amount = float(amount)

                if amount > 0:
                    expenses.append({
                        "title": title,
                        "amount": amount,
                        "category": category
                    })
            except ValueError:
                pass

        return redirect("/")

    total = sum(expense["amount"] for expense in expenses)

    html = """
    <html>
    <head>
        <title>Expense Tracker</title>
    </head>

    <body style="font-family: Arial; margin: 40px;">

        <h1>My Expense Tracker</h1>

        <h2>Add New Expense</h2>

        <form method="POST">

            <input type="text" name="title"
                   placeholder="Expense name" required>

            <input type="number" name="amount"
                   placeholder="Amount" min="0.01"
                   step="0.01" required>

            <select name="category" required>
                <option value="Food">Food</option>
                <option value="Travel">Travel</option>
                <option value="Shopping">Shopping</option>
                <option value="Other">Other</option>
            </select>

            <button type="submit">Add Expense</button>

        </form>

        <h2>Total Expenses: Rs. {{ total }}</h2>

        <h2>Expense History</h2>

        <ul>
        {% for expense in expenses %}
            <li>
                {{ expense.title }} -
                Rs. {{ "%.2f"|format(expense.amount) }} -
                {{ expense.category }}
            </li>
        {% endfor %}
        </ul>

    </body>
    </html>
    """

    return render_template_string(
        html,
        expenses=expenses,
        total=total
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
