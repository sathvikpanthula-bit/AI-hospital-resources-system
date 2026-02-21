import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "hospital_system.db")

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

resources_list = [
    ("ICU ", 100, 100),
    ("General Beds", 250, 250),
    # ("Emergency Beds", 60, 60),
    # ("Ventilators", 40, 40),
    ("Oxygen Cylinders", 300, 300),
    ("Dialysis Machines", 20, 20),
    # ("Operation Theatres", 10, 10),
    ("Ambulances", 15, 15),
    ("Nurses On Duty", 120, 120),
    ("Doctors On Duty", 60, 60),

    ("Pediatric Beds", 80, 80),
    ("Isolation Beds", 50, 50),
    ("Cardiac Monitors", 30, 30),
    ("ECG Machines", 15, 15     ),
    ("Ultrasound Machines", 10, 10),
    ("X-Ray Machines", 8, 8),
    ("CT Scanners", 5, 5),
    ("MRI Machines", 3, 3),
    ("Infusion Pumps", 70, 70),
    ("Syringe Pumps", 40, 40    ),

    ("Blood Units O+", 200, 200),
    ("Blood Units A+", 180, 180),
    ("Blood Units B+", 150, 150),
    ("Blood Units AB+", 100, 100),
    ("Blood Units O-", 80, 80),
    ("Plasma Units", 120, 120),
    ("Platelet Units", 140, 140),
    ("Wheelchairs", 60, 60),
    ("Stretchers", 40, 40),
    ("Defibrillators", 12, 12),

    ("Surgical Kits", 100, 100),
    ("PPE Kits", 500, 500),
    ("Gloves Boxes", 1000, 1000),
    ("Face Masks", 2000, 2000),
    ("Sanitizer Bottles", 1500, 1500),
    ("Oxygen Masks", 600, 600),
    ("IV Fluids", 800, 800),
    ("Blood Pressure Monitors", 70, 70),
    ("Thermometers", 150, 150),
    ("Pulse Oximeters", 120, 120)
]

cursor.executemany(
    "INSERT INTO resources (name, total, available) VALUES (?, ?, ?)",
    resources_list
)

conn.commit()
conn.close()

print("✅ Resources inserted successfully!")