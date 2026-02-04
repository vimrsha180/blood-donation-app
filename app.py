from flask import Flask, render_template, request
import csv
import os
import smtplib
from email.mime.text import MIMEText

app = Flask(__name__)
DONOR_FILE = "donors.csv"

# ---------------- HOME ----------------
@app.route('/')
def index():
    return render_template('index.html')

# ---------------- REGISTER DONOR ----------------
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        data = [
            request.form['name'],
            request.form['age'],
            request.form['gender'],
            request.form['blood_group'],
            request.form['phone'],
            request.form['email'],
            request.form['city'],
            request.form['pincode'],
            request.form['last_donation'],
            request.form['availability']
        ]

        with open(DONOR_FILE, 'a', newline='') as file:
            writer = csv.writer(file)

            if os.stat(DONOR_FILE).st_size == 0:
                writer.writerow([
                    'name','age','gender','blood_group','phone',
                    'email','city','pincode','last_donation','availability'
                ])

            writer.writerow(data)

        return "Donor Registered Successfully ✅"

    return render_template('register.html')

# ---------------- REQUEST BLOOD ----------------
@app.route('/request', methods=['GET', 'POST'])
def request_blood():
    donors = []

    if request.method == 'POST':
        blood = request.form['blood_group']
        city = request.form['city']
        hospital = request.form['hospital']

        with open(DONOR_FILE, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if (
                    row['blood_group'].strip().lower() == blood.strip().lower()
                    and row['city'].strip().lower() == city.strip().lower()
                    and row['availability'].strip().lower() == 'yes'
                ):
                    donors.append(row)

        return render_template(
            'matched.html',
            donors=donors,
            hospital=hospital,
            blood_group=blood
        )

    return render_template('request.html')

        
    
# ---------------- EMAIL SENDER ----------------
def send_email(to_email, name, hospital, blood):
    sender = "bloodbankofficialfinder@gmail.com"
    password = "zijcdehhnkknlxzl"

    body = f"""
Hello {name},

Urgent Blood Donation Request.

Blood Group: {blood}
Hospital: {hospital}

Please help if available.

Thank you,
Blood Donation app
"""

    msg = MIMEText(body)
    msg['Subject'] = "Blood Donation Request"
    msg['From'] = sender
    msg['To'] = to_email

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
        server.login(sender, password)
        server.send_message(msg)

@app.route('/send_email', methods=['POST'])
def email():
    send_email(
        request.form['email'],
        request.form['name'],
        request.form['hospital'],
        request.form['blood_group']
    )
    return "Email Sent Successfully 📧"

# ---------------- RUN ----------------
if __name__ == '__main__':
    if __name__ == "__main__":
     app.run(host="0.0.0.0", port=10000)
