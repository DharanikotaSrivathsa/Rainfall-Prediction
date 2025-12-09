# app.py

from flask import Flask, render_template, request, redirect, flash
import pickle
import pandas as pd
import mysql.connector
import smtplib
from email.message import EmailMessage

app = Flask(__name__)
app.secret_key = "rainfall_secret_key"

# Load the ML model
with open("model/rainfall_model.pkl", "rb") as f:
    model = pickle.load(f)

# MySQL connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    port=3305,
    password="123456789",  # Put your MySQL password here
    database="rainfall_system"
)
cursor = db.cursor()

# Home → registration page
@app.route("/", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]

        cursor.execute("INSERT INTO users (name, email) VALUES (%s, %s)", (name, email))
        db.commit()
        flash("Registration successful!")
        return redirect("/predict")

    return render_template("register.html")

# Weather input & prediction page
@app.route("/predict", methods=["GET", "POST"])
def predict():
    result = None
    if request.method == "POST":
        temp = float(request.form["temperature"])
        humidity = float(request.form["humidity"])
        wind = float(request.form["wind"])
        pressure = float(request.form["pressure"])

        input_data = pd.DataFrame([[temp, humidity, wind, pressure]], columns=["Temperature", "Humidity", "WindSpeed", "Pressure"])
        prediction = model.predict(input_data)[0]

        result = "🌧️ Rain Expected" if prediction == 1 else "☀️ No Rain Expected"

        if prediction == 1:
            send_alerts()

    return render_template("predict.html", result=result)

# Function to send email to all registered users
def send_alerts():
    cursor.execute("SELECT email FROM users")
    emails = cursor.fetchall()

    msg = EmailMessage()
    msg["Subject"] = "🌧️ Rainfall Alert"
    msg["From"] = "your-email@gmail.com"         # Change this
    msg.set_content("Rain is predicted. Please take precautions!")

    # Gmail SMTP setup
    server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
    server.login("srivathsadh@gmail.com", "grmm dflh ysdt wgnm")  # Use app password

    for email in emails:
        msg["To"] = email[0]
        server.send_message(msg)
        del msg["To"]  # Reset for next user

    server.quit()

if __name__ == "__main__":
    app.run(debug=True)
