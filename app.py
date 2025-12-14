from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    name = ""
    if request.method == "POST":
        name = request.form.get("name")

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Welcome App</title>
    </head>
    <body>
        <h2>Welcome App</h2>

        <form method="POST">
            <input type="text" name="name" placeholder="Enter your name" required>
            <button type="submit">Submit</button>
        </form>

        {"<h3>Welcome, " + name + "!</h3>" if name else ""}
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True,port=5000)
