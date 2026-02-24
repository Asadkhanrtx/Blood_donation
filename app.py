
from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="asad-database.c3oc42g2agem.ap-south-1.rds.amazonaws.com",
    user="admin",
    password="Asad2907",
    database="blood_bank"
)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/register')
def register():
    return render_template("register.html")

@app.route('/request')
def request_blood():
    return render_template("request.html")

@app.route('/save', methods=['POST'])
def save():
    data = request.form
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO donors (name, age, blood_group, phone, city) VALUES (%s,%s,%s,%s,%s)",
        (data['name'], data['age'], data['blood_group'], data['phone'], data['city'])
    )
    db.commit()
    return redirect('/success')

@app.route('/save_request', methods=['POST'])
def save_request():
    data = request.form
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO requests (patient_name, blood_group, phone, hospital, city) VALUES (%s,%s,%s,%s,%s)",
        (data['patient_name'], data['blood_group'], data['phone'], data['hospital'], data['city'])
    )
    db.commit()
    return redirect('/success')

@app.route('/success')
def success():
    return render_template("success.html")

if __name__ == "__main__":
    app.run(debug=True)
