import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "hospital_system.db")

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

medicines_list = [
    ("Ciprofloxacin", 500, 500),
    ("Levofloxacin", 600, 600),
    ("Clindamycin", 400, 400),
    ("Doxycycline", 700, 700),
    ("Ofloxacin", 550, 550),
    ("Metronidazole", 800, 800),
    ("Pantoprazole", 900, 900),
    ("Omeprazole", 750, 750),
    ("Ranitidine", 600, 600),
    ("Esomeprazole", 650, 650),

    ("Losartan", 1000, 1000),
    ("Amlodipine", 950, 950),
    ("Atenolol", 700, 700),
    ("Telmisartan", 850, 850),
    ("Ramipril", 600, 600),
    ("Hydrochlorothiazide", 500, 500),
    ("Furosemide", 700, 700),
    ("Spironolactone", 400, 400),
    ("Warfarin", 300, 300),
    ("Clopidogrel", 800, 800),

    ("Atorvastatin", 900, 900),
    ("Rosuvastatin", 850, 850),
    ("Simvastatin", 700, 700),
    ("Metoprolol", 600, 600),
    ("Propranolol", 500, 500),
    ("Digoxin", 350, 350),
    ("Nitroglycerin", 400, 400),
    ("Isosorbide", 450, 450),
    ("Aspirin Low Dose", 1200, 1200),
    ("Heparin", 300, 300),

    ("Ceftriaxone", 600, 600),
    ("Cefixime", 700, 700),
    ("Cefuroxime", 650, 650),
    ("Vancomycin", 400, 400),
    ("Meropenem", 300, 300),
    ("Imipenem", 250, 250),
    ("Linezolid", 350, 350),
    ("Tobramycin", 280, 280),
    ("Gentamicin", 300, 300),
    ("Amikacin", 350, 350),

    ("Insulin Glargine", 500, 500),
    ("Insulin Regular", 450, 450),
    ("Glimepiride", 700, 700),
    ("Gliclazide", 600, 600),
    ("Pioglitazone", 500, 500),
    ("Sitagliptin", 650, 650),
    ("Vildagliptin", 500, 500),
    ("Empagliflozin", 600, 600),
    ("Canagliflozin", 400, 400),
    ("Liraglutide", 300, 300),

    ("Prednisone", 800, 800),
    ("Dexamethasone", 600, 600),
    ("Hydrocortisone", 500, 500),
    ("Betamethasone", 450, 450),
    ("Methylprednisolone", 550, 550),
    ("Tacrolimus", 200, 200),
    ("Cyclosporine", 300, 300),
    ("Azathioprine", 250, 250),
    ("Mycophenolate", 350, 350),
    ("Methotrexate", 400, 400),

    ("Sertraline", 700, 700),
    ("Fluoxetine", 650, 650),
    ("Escitalopram", 600, 600),
    ("Paroxetine", 500, 500),
    ("Citalopram", 550, 550),
    ("Diazepam", 400, 400),
    ("Lorazepam", 450, 450),
    ("Alprazolam", 500, 500),
    ("Clonazepam", 600, 600),
    ("Olanzapine", 350, 350),

    ("Salbutamol", 700, 700),
    ("Montelukast", 600, 600),
    ("Budesonide", 500, 500),
    ("Fluticasone", 450, 450),
    ("Ipratropium", 300, 300),
    ("Tiotropium", 350, 350),
    ("Cetirizine", 800, 800),
    ("Levocetirizine", 600, 600),
    ("Fexofenadine", 650, 650),
    ("Loratadine", 700, 700),

    ("Ondansetron", 500, 500),
    ("Domperidone", 600, 600),
    ("Loperamide", 450, 450),
    ("ORS Powder", 1000, 1000),
    ("Zinc Tablets", 800, 800),
    ("Vitamin D3", 1200, 1200),
    ("Calcium Carbonate", 900, 900),
    ("Iron Tablets", 1000, 1000),
    ("Folic Acid", 1100, 1100),
    ("Multivitamin", 1300, 1300)
]

cursor.executemany(
    "INSERT INTO medicines (name, total, available) VALUES (?, ?, ?)",
    medicines_list
)

conn.commit()
conn.close()

print("✅ 100 Medicines inserted successfully!")