import sqlite3

def connect_db():
    conn = sqlite3.connect("hospital.db")
    return conn

def get_all_tables(conn):
    cursor = conn.cursor()
    # Query to fetch all table names
    query = """CREATE TABLE IF NOT EXISTS medicines (
    medicine_id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER NOT NULL,
    name TEXT NOT NULL,
    description TEXT,
    price REAL NOT NULL,
    stock INTEGER NOT NULL,
    expiry_date DATE NOT NULL,
    dosage TEXT NOT NULL,
    frequency TEXT NOT NULL,
    start_date DATE NOT NULL,
    end_date DATE NOT NULL,
    FOREIGN KEY(patient_id) REFERENCES patients(patient_id)
);

"""

    cursor.execute(query)

    cursor.close()

def main():
    conn = connect_db()
    
    # Check all tables
    get_all_tables(conn)

    # Close the connection
    conn.close()

if __name__ == "__main__":
    main()
