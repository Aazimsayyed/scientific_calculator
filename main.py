from flask import Flask, render_template, request
import math

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    if request.method == "POST":
        num1 = request.form.get("num1")
        num2 = request.form.get("num2")
        operation = request.form.get("operation")

        try:
            n1 = float(num1) if num1 else 0
            n2 = float(num2) if num2 else 0

            if operation == "add":
                result = n1 + n2
            elif operation == "subtract":
                result = n1 - n2
            elif operation == "multiply":
                result = n1 * n2
            elif operation == "divide":
                result = n1 / n2 if n2 != 0 else "Error: Divide by 0"
            elif operation == "power":
                result = math.pow(n1, n2)
            elif operation == "sqrt":
                result = math.sqrt(n1)
            elif operation == "sin":
                result = math.sin(math.radians(n1))
            elif operation == "cos":
                result = math.cos(math.radians(n1))
            elif operation == "tan":
                result = math.tan(math.radians(n1))
            elif operation == "log":
                result = math.log(n1) if n1 > 0 else "Error: log of non-positive"
        except:
            result = "Invalid input"

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
