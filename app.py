from flask import Flask, render_template, request, redirect, url_for, session
import pickle
import pandas as pd

app = Flask(__name__)
app.secret_key = "secret123"

ct, model = pickle.load(open("model.pkl","rb"))

# HOME PAGE
@app.route("/")
def home():
    return render_template("home.html")


# LOGIN PAGE
@app.route("/login", methods=["GET","POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if username == "admin" and password == "1234":
            session["user"] = username
            return redirect("/predict")

        else:
            return "Invalid Login"

    return render_template("login.html")

# REGISTER PAGE
@app.route("/register", methods=["GET","POST"])
def register():

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        # For now just redirect to login after register
        return redirect("/login")

    return render_template("register.html")


# LOGOUT
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/")


# PREDICTION PAGE
@app.route("/predict", methods=["GET","POST"])
def predict():

    if "user" not in session:
        return redirect("/login")

    if request.method == "POST":

        car_name = request.form["car_name"]
        present_price = float(request.form["present_price"])

        data = pd.DataFrame([[car_name,present_price]],
                            columns=["Car_Name","Present_Price"])

        data = ct.transform(data)

        prediction = model.predict(data)

        result = round(prediction[0],2)

        return render_template("predict.html",
                               prediction_text=f"Predicted Selling Price: {result}")

    return render_template("predict.html")


if __name__ == "__main__":
    app.run(debug=True)