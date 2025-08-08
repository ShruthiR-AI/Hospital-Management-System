from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hospital.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)

class Department(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    head = db.Column(db.String(50), nullable=False)

class Doctor(db.Model):
    doctor_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(50), nullable=False)
    specialization = db.Column(db.String(50), nullable=False)
    years_of_experience = db.Column(db.Integer, nullable=False)
    room_number = db.Column(db.String(20), nullable=False)
    department_id = db.Column(db.Integer, db.ForeignKey('department.id'), nullable=False)

class Nurse(db.Model):
    nurse_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(50), nullable=False)
    shift_timing = db.Column(db.String(20), nullable=False)
    department_id = db.Column(db.Integer, db.ForeignKey('department.id'), nullable=False)

class Staff(db.Model):
    staff_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(50), nullable=False)
    role = db.Column(db.String(50), nullable=False)
    shift_timing = db.Column(db.String(20), nullable=False)
    department_id = db.Column(db.Integer, db.ForeignKey('department.id'), nullable=False)

class Patient(db.Model):
    patient_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(100), nullable=False)  # Patient name
    dob = db.Column(db.Date, nullable=False)  # Date of birth
    gender = db.Column(db.String(10), nullable=False)  # Gender
    phone = db.Column(db.String(20))  # Optional phone number
    email = db.Column(db.String(50))  # Optional email
    address = db.Column(db.String(200))  # Optional address
    blood_group = db.Column(db.String(5))  # Optional blood group
    insurance_info = db.Column(db.Text)  # Optional insurance information
    medical_history = db.Column(db.Text)  # Optional medical history
    room_number = db.Column(db.String(20))  # Room number

class Bill(db.Model):
    bill_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patient.patient_id'), nullable=False)
    amount = db.Column(db.Float, nullable=False)  # Amount to be billed
    description = db.Column(db.Text)  # Description of the bill
    status = db.Column(db.String(20), nullable=False)  # Status (e.g., 'Paid', 'Pending')
    bill_date = db.Column(db.Date, nullable=False)  # Date of the bill

class Medicines(db.Model):
    medicine_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patient.patient_id'), nullable=False)
    name = db.Column(db.String(100), nullable=False)  # Medicine name
    description = db.Column(db.Text)  # Description of the medicine
    price = db.Column(db.Float, nullable=False)  # Price of the medicine
    stock = db.Column(db.Integer, nullable=False)  # Stock of the medicine
    expiry_date = db.Column(db.Date, nullable=False)  # Expiry date of the medicine
    dosage = db.Column(db.String(20), nullable=False)  # Dosage of the medicine
    frequency = db.Column(db.String(20), nullable=False)  # Frequency of the medicine
    start_date = db.Column(db.Date, nullable=False)  # Start date of the medicine
    end_date = db.Column(db.Date, nullable=False)  # End date of the medicine


    # Relationship to Patient (optional, for easier access to Patient data)
    patient = db.relationship('Patient', backref='bill')




