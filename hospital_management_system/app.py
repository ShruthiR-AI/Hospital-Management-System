from flask import Flask, render_template, redirect, url_for, request, session, flash
from datetime import timedelta
import sqlite3
import uuid
from datetime import date

app = Flask(__name__)
app.secret_key = "your_secret_key"
app.permanent_session_lifetime = timedelta(minutes=30)

# Predefined user for login
users = {"admin": "password123"}

def connect_db():
    conn = sqlite3.connect("hospital.db")
    return conn

@app.route("/")
def home():
    if "user" in session:
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))

@app.route("/login", methods=["POST", "GET"])
def login():
    if request.method == "POST":
        user = request.form["username"]
        password = request.form["password"]
        if user in users and users[user] == password:
            session.permanent = True
            session["user"] = user
            flash("Login Successful!", "info")
            return redirect(url_for("dashboard"))
        else:
            flash("Invalid credentials. Try again.", "error")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop("user", None)
    flash("Logged out successfully", "info")
    return redirect(url_for("login"))

@app.route("/dashboard")
def dashboard():
    selected_patient_id = 1  # Set this based on your logic
    return render_template('dashboard.html', selected_patient_id=selected_patient_id)
    if "user" in session:
        return render_template("dashboard.html")
    else:
        flash("Please log in first.", "warning")
        return redirect(url_for("login"))

# Departments Section
departments_data = [
    {"name": "Cardiology", "head": "Dr. John Doe"},
    {"name": "Neurology", "head": "Dr. Jane Smith"},
    {"name": "Emergency", "head": "Dr. Mike Andrews"}
]

@app.route("/departments", methods=["GET", "POST"])
def departments():
    if "user" in session:
        if request.method == "POST":
            department_name = request.form.get("department_name")
            department_head = request.form.get("department_head")
            departments_data.append({"name": department_name, "head": department_head})
            flash(f"Department '{department_name}' added successfully.", "success")
        return render_template("department.html", departments=departments_data)
    return redirect(url_for("login"))

@app.route("/departments/edit/<int:index>", methods=["GET", "POST"])
def edit_department(index):
    if "user" in session:
        if request.method == "POST":
            department_name = request.form.get("department_name")
            department_head = request.form.get("department_head")
            departments_data[index]["name"] = department_name
            departments_data[index]["head"] = department_head
            return redirect(url_for('departments'))
        department = departments_data[index]
        return render_template("edit_department.html", department=department, index=index)
    return redirect(url_for("login"))

@app.route("/departments/delete/<int:index>", methods=["POST"])
def delete_department(index):
    if "user" in session:
        departments_data.pop(index)
        return redirect(url_for('departments'))
    return redirect(url_for("login"))

# Staff Section
doctors_data = [
    {"name": "Dr. John Doe", "specialization": "Cardiology", "department": "Cardiology"},
    {"name": "Dr. Jane Smith", "specialization": "Neurology", "department": "Neurology"}
]

nurses_data = [
    {"name": "Nurse Lisa", "department": "Cardiology"},
    {"name": "Nurse Emily", "department": "Emergency"}
]

other_staff_data = [
    {"name": "James", "role": "Receptionist", "department": "Reception"},
    {"name": "Henry", "role": "Admin Staff", "department": "Administration"}
]

@app.route("/staff", methods=["GET", "POST"])
def staff():
    if "user" in session:
        if request.method == "POST":
            if "add_doctor" in request.form:
                doctor = {
                    "doctor_id": len(doctors_data) + 1,
                    "name": request.form.get("name"),
                    "phone": request.form.get("phone"),
                    "email": request.form.get("email"),
                    "specialization": request.form.get("specialization"),
                    "years_of_experience": request.form.get("years_of_experience"),
                    "room_number": request.form.get("room_number"),
                    "department_id": request.form.get("department_id")
                }
                doctors_data.append(doctor)

            elif "add_nurse" in request.form:
                nurse = {
                    "nurse_id": len(nurses_data) + 1,
                    "name": request.form.get("name"),
                    "phone": request.form.get("phone"),
                    "email": request.form.get("email"),
                    "shift_timing": request.form.get("shift_timing"),
                    "department_id": request.form.get("department_id")
                }
                nurses_data.append(nurse)

            elif "add_staff" in request.form:
                staff_member = {
                    "staff_id": len(other_staff_data) + 1,
                    "name": request.form.get("name"),
                    "phone": request.form.get("phone"),
                    "email": request.form.get("email"),
                    "role": request.form.get("role"),
                    "shift_timing": request.form.get("shift_timing"),
                    "department_id": request.form.get("department_id")
                }
                other_staff_data.append(staff_member)

        return render_template("staff.html", doctors=doctors_data, nurses=nurses_data, other_staff=other_staff_data, departments=departments_data)
    return redirect(url_for("login"))

@app.route("/staff/delete_doctor/<int:index>", methods=["POST"])
def delete_doctor(index):
    if "user" in session:
        if 0 <= index < len(doctors_data):
            del doctors_data[index]
        return redirect(url_for("staff"))

@app.route("/staff/delete_nurse/<int:index>", methods=["POST"])
def delete_nurse(index):
    if "user" in session:
        if 0 <= index < len(nurses_data):
            del nurses_data[index]
        return redirect(url_for("staff"))

@app.route("/staff/delete_staff/<int:index>", methods=["POST"])
def delete_staff(index):
    if "user" in session:
        if 0 <= index < len(other_staff_data):
            del other_staff_data[index]
        return redirect(url_for("staff"))

@app.route("/staff/edit_doctor/<int:index>", methods=["GET", "POST"])
def edit_doctor(index):
    if "user" in session:
        if request.method == "POST":
            doctors_data[index]["name"] = request.form.get("name")
            doctors_data[index]["phone"] = request.form.get("phone")
            doctors_data[index]["email"] = request.form.get("email")
            doctors_data[index]["specialization"] = request.form.get("specialization")
            doctors_data[index]["years_of_experience"] = request.form.get("years_of_experience")
            doctors_data[index]["room_number"] = request.form.get("room_number")
            doctors_data[index]["department_id"] = request.form.get("department_id")
            return redirect(url_for("staff"))
        return render_template("edit_doctor.html", doctor=doctors_data[index], departments=departments_data)

@app.route("/staff/edit_nurse/<int:index>", methods=["GET", "POST"])
def edit_nurse(index):
    if "user" in session:
        if request.method == "POST":
            nurses_data[index]["name"] = request.form.get("name")
            nurses_data[index]["phone"] = request.form.get("phone")
            nurses_data[index]["email"] = request.form.get("email")
            nurses_data[index]["shift_timing"] = request.form.get("shift_timing")
            nurses_data[index]["department_id"] = request.form.get("department_id")
            return redirect(url_for("staff"))
        return render_template("edit_nurse.html", nurse=nurses_data[index], departments=departments_data)

@app.route("/staff/edit_staff/<int:index>", methods=["GET", "POST"])
def edit_staff(index):
    if "user" in session:
        if request.method == "POST":
            other_staff_data[index]["name"] = request.form.get("name")
            other_staff_data[index]["phone"] = request.form.get("phone")
            other_staff_data[index]["email"] = request.form.get("email")
            other_staff_data[index]["role"] = request.form.get("role")
            other_staff_data[index]["shift_timing"] = request.form.get("shift_timing")
            other_staff_data[index]["department_id"] = request.form.get("department_id")
            return redirect(url_for("staff"))
        return render_template("edit_staff.html", staff=other_staff_data[index], departments=departments_data)
    
@app.route("/billing", methods=["GET", "POST"])
def billing():
    conn = connect_db()
    cursor = conn.cursor()

    # Handling bill addition
    if request.method == "POST":
        if "add_bill" in request.form:
            # Fetching form data
            patient = request.form.get("patient")
            amount = request.form.get("amount")
            description = request.form.get("description")
            status = request.form.get("status")  # Fetching the status from the dropdown

            # Ensure correct data types
            try:
                patient = int(patient)  # Convert patient ID to integer
                amount = float(amount)   # Convert amount to a numeric value
            except ValueError:
                flash("Please ensure that patient ID is an integer and amount is a valid number.", "danger")
                return redirect(url_for('billing'))

            # Get the current date for the bill date
            bill_date = date.today()

            # Insert the bill into the billing table (bill_id will be auto-generated)
            query = """INSERT INTO bill (patient_id, amount, description, status, bill_date) VALUES (?, ?, ?, ?, ?)"""
            try:
                cursor.execute(query, (patient, amount, description, status, bill_date))
                conn.commit()
                flash("Bill added successfully!", "success")
            except sqlite3.IntegrityError as e:
                flash(f"Database error: {str(e)}", "danger")
            except sqlite3.Error as e:
                flash(f"Database error: {str(e)}", "danger")

        elif "delete_bill" in request.form:
            bill_id = request.form.get("bill_id")  # Fetching the bill_id to delete
            
            # Ensure bill_id is an integer
            try:
                bill_id = int(bill_id)
                # Delete the bill from the billing table
                query = """DELETE FROM bill WHERE bill_id = ?"""
                cursor.execute(query, (bill_id,))
                conn.commit()
                flash("Bill deleted successfully!", "success")
            except ValueError:
                flash("Invalid bill ID.", "danger")
            except sqlite3.Error as e:
                flash(f"Database error: {str(e)}", "danger")

    # Fetch all bills from the database
    cursor.execute("SELECT bill_id, patient_id, amount, description, status, bill_date FROM bill")
    bills_data = cursor.fetchall()

    # Close the connection
    conn.close()

    # Render the template with the list of bills
    return render_template("billing.html", bills=bills_data)

# Patient Management
@app.route("/patients", methods=["GET", "POST"])
def patients():
    if "user" in session:
        conn = connect_db()
        cursor = conn.cursor()

        if request.method == "POST":
            patient_data = (
                request.form.get("name"),
                request.form.get("dob"),
                request.form.get("gender"),
                request.form.get("phone"),
                request.form.get("email"),
                request.form.get("address"),
                request.form.get("blood_group"),
                request.form.get("insurance_info"),
                request.form.get("medical_history"),
                request.form.get("room_number")
            )
            query = """INSERT INTO patients (name, dob, gender, phone, email, address, blood_group, 
                       insurance_info, medical_history, room_number) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)"""
            cursor.execute(query, patient_data)
            conn.commit()
            flash("Patient added successfully!", "success")

        cursor.execute("SELECT * FROM patients")
        patients_data = cursor.fetchall()
        conn.close()
        return render_template("patients.html", patients=patients_data)
    return redirect(url_for("login"))

@app.route("/patients/edit/<int:id>", methods=["GET", "POST"])
def edit_patient(id):
    if "user" in session:
        conn = connect_db()
        cursor = conn.cursor()

        if request.method == "POST":
            patient_data = (
                request.form.get("name"),
                request.form.get("dob"),
                request.form.get("gender"),
                request.form.get("phone"),
                request.form.get("email"),
                request.form.get("address"),
                request.form.get("blood_group"),
                request.form.get("insurance_info"),
                request.form.get("medical_history"),
                request.form.get("room_number"),
                id
            )
            query = """UPDATE patients SET name=?, dob=?, gender=?, phone=?, email=?, address=?, blood_group=?, 
                       insurance_info=?, medical_history=?, room_number=? WHERE id=?"""
            cursor.execute(query, patient_data)
            conn.commit()
            flash("Patient details updated successfully!", "success")
            return redirect(url_for("patients"))

        cursor.execute("SELECT * FROM patients WHERE id=?", (id,))
        patient = cursor.fetchone()
        conn.close()
        return render_template("edit_patient.html", patient=patient)
    return redirect(url_for("login"))

@app.route("/patients/delete/<int:id>", methods=["POST"])
def delete_patient(id):
    if "user" in session:
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM patients WHERE id=?", (id,))
        conn.commit()
        conn.close()
        flash("Patient deleted successfully!", "success")
    return redirect(url_for("patients"))


# Appointments Section
appointments_data = []

@app.route("/appointments", methods=["GET", "POST"])
def appointments():
    if "user" in session:
        if request.method == "POST":
            appointment_date = request.form.get("appointment_date")
            patient_name = request.form.get("patient_name")
            doctor_name = request.form.get("doctor_name")
            appointment_details = request.form.get("appointment_details")

            appointments_data.append({
                "date": appointment_date,
                "patient_name": patient_name,
                "doctor_name": doctor_name,
                "details": appointment_details
            })
            flash("Appointment added successfully.", "success")
        
        return render_template("appointments.html", appointments=appointments_data)
    
    flash("Please log in first.", "warning")
    return redirect(url_for("login"))

# Medicines Section
@app.route("/medicines", methods=["GET", "POST"])
def medicines():
    if "user" in session:
        conn = connect_db()
        cursor = conn.cursor()

        if request.method == "POST":
            if "add_medicine" in request.form:
                medicine_data = (
                    request.form.get("patient_id"),
                    request.form.get("name"),
                    request.form.get("description"),
                    request.form.get("price"),
                    request.form.get("stock"),
                    request.form.get("expiry_date"),
                    request.form.get("dosage"),
                    request.form.get("frequency"),
                    request.form.get("start_date"),
                    request.form.get("end_date")
                )
                query = """INSERT INTO medicines (patient_id, name, description, price, stock, expiry_date, 
                           dosage, frequency, start_date, end_date) 
                           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)"""
                cursor.execute(query, medicine_data)
                conn.commit()
                flash("Medicine added successfully!", "success")

            elif "delete_medicine" in request.form:
                medicine_id = request.form.get("medicine_id")
                cursor.execute("DELETE FROM medicines WHERE medicine_id = ?", (medicine_id,))
                conn.commit()
                flash("Medicine deleted successfully!", "success")

        cursor.execute("SELECT * FROM medicines")
        medicines_data = cursor.fetchall()
        conn.close()

        return render_template("medicines.html", medicines=medicines_data)
    return redirect(url_for("login"))

@app.route("/medicines/edit/<int:id>", methods=["GET", "POST"])
def edit_medicine(id):
    if "user" in session:
        conn = connect_db()
        cursor = conn.cursor()

        if request.method == "POST":
            medicine_data = (
                request.form.get("patient_id"),
                request.form.get("name"),
                request.form.get("description"),
                request.form.get("price"),
                request.form.get("stock"),
                request.form.get("expiry_date"),
                request.form.get("dosage"),
                request.form.get("frequency"),
                request.form.get("start_date"),
                request.form.get("end_date"),
                id
            )
            query = """UPDATE medicines SET patient_id=?, name=?, description=?, price=?, stock=?, expiry_date=?, 
                       dosage=?, frequency=?, start_date=?, end_date=? WHERE medicine_id=?"""
            cursor.execute(query, medicine_data)
            conn.commit()
            flash("Medicine details updated successfully!", "success")
            return redirect(url_for("medicines"))

        cursor.execute("SELECT * FROM medicines WHERE medicine_id=?", (id,))
        medicine = cursor.fetchone()
        conn.close()
        return render_template("edit_medicine.html", medicine=medicine)
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)
