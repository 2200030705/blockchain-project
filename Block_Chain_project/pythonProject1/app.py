from flask import Flask, render_template, request, redirect, url_for
from blockchain import Blockchain, Transaction
from datetime import datetime
import csv

app = Flask(__name__)
bc = Blockchain()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    patient_id = request.form['patient_id']
    patient_name = request.form['patient_name']
    age = request.form['age']
    gender = request.form['gender']
    hospital_id = request.form['hospital_id']
    record = request.form['record']
    doctor = request.form['doctor']
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    tx = Transaction(patient_id, patient_name, age, gender, hospital_id, record, doctor, timestamp)
    bc.add_transaction(tx)
    bc.mine()
    return redirect(url_for('chain'))

@app.route('/chain')
def chain():
    return render_template('chain.html', blocks=bc.get_chain())

@app.route('/data')
def data():
    csv_path = r'C:\\Users\\Deepa\\Python_Django\\Block_Chain_project\\pythonProject1\\healthcare_50k_records.csv'
    with open(csv_path, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        count = 0
        for row in reader:
            tx = Transaction(
                row['PatientID'],
                row['Name'],
                row['Age'],
                row['Gender'],
                row['HospitalID'],
                row['RecordDetails'],
                row['Doctor'],
                row['Timestamp']
            )
            bc.add_transaction(tx)
            count += 1
            if count % 1000 == 0:
                bc.mine()
        if bc.unconfirmed_transactions:
            bc.mine()
    return redirect(url_for('chain'))

if __name__ == '__main__':
    app.run(debug=True, port=5001)