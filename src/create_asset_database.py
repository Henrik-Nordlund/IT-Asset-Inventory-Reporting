import sqlite3
from pathlib import Path


# Define database location
project_root = Path(__file__).resolve().parent.parent
database_path = project_root / "data" / "asset_inventory.db"


# Create database connection
connection = sqlite3.connect(database_path)

print(f"Database created at: {database_path}")

# Create assets table
connection.execute("""
    CREATE TABLE IF NOT EXISTS assets (
        asset_id INTEGER PRIMARY KEY,
        asset_name TEXT NOT NULL,
        asset_type TEXT NOT NULL,
        manufacturer TEXT,
        model TEXT,
        assigned_to TEXT,
        department TEXT,
        operating_system TEXT,
        purchase_date TEXT,
        warranty_expiry TEXT,
        asset_status TEXT NOT NULL,
        location TEXT,
        purchase_cost REAL
    )
""")

connection.commit()

print("Assets table created successfully.")

assets = [
    # Laptops (LAP-001 to LAP-010)
    ("LAP-001", "Laptop", "Dell", "Latitude 5440", "Anna Svensson", "Finance", "Windows 11", "2024-03-15", "2027-03-15", "In use", "Stockholm", 14500.00),
    ("LAP-002", "Laptop", "Lenovo", "ThinkPad T14", "Erik Johansson", "IT", "Windows 11", "2023-08-20", "2026-08-20", "In use", "Stockholm", 16200.00),
    ("LAP-003", "Laptop", "HP", "EliteBook 840", "Maria Andersson", "HR", "Windows 11", "2022-05-10", "2025-05-10", "In use", "Gothenburg", 13800.00),
    ("LAP-004", "Laptop", "Dell", "Latitude 7440", "Johan Nilsson", "Sales", "Windows 11", "2024-01-12", "2027-01-12", "In use", "Malmö", 17800.00),
    ("LAP-005", "Laptop", "Apple", "MacBook Pro 14", "Sara Lindberg", "Marketing", "macOS", "2023-11-05", "2026-11-05", "In use", "Stockholm", 24900.00),
    ("LAP-006", "Laptop", "Lenovo", "ThinkPad X1 Carbon", "Peter Berg", "Management", "Windows 11", "2021-06-18", "2024-06-18", "In use", "Stockholm", 19500.00),
    ("LAP-007", "Laptop", "HP", "ProBook 450", "Linda Karlsson", "Finance", "Windows 11", "2024-04-22", "2027-04-22", "In use", "Gothenburg", 11900.00),
    ("LAP-008", "Laptop", "Dell", "Latitude 5430", "Anders Holm", "IT", "Windows 11", "2022-09-14", "2025-09-14", "Under repair", "Stockholm", 13200.00),
    ("LAP-009", "Laptop", "Lenovo", "ThinkPad E14", None, "HR", "Windows 11", "2023-02-10", "2026-02-10", "In storage", "Malmö", 10500.00),
    ("LAP-010", "Laptop", "Apple", "MacBook Air M2", "Karin Ek", "Marketing", "macOS", "2024-02-28", "2027-02-28", "In use", "Gothenburg", 15900.00),

    # Desktops (DES-001 to DES-005)
    ("DES-001", "Desktop", "Dell", "OptiPlex 7010", "Mats Olsson", "Finance", "Windows 11", "2023-05-15", "2026-05-15", "In use", "Stockholm", 11200.00),
    ("DES-002", "Desktop", "HP", "EliteDesk 800", "Eva Lund", "HR", "Windows 11", "2022-08-10", "2025-08-10", "In use", "Gothenburg", 10800.00),
    ("DES-003", "Desktop", "Lenovo", "ThinkCentre M80", None, "IT", "Windows 11", "2021-03-20", "2024-03-20", "In storage", "Stockholm", 9500.00),
    ("DES-004", "Desktop", "Dell", "OptiPlex 5090", "Oskar Bergström", "Sales", "Windows 10", "2021-11-12", "2024-11-12", "In use", "Malmö", 8900.00),
    ("DES-005", "Desktop", "HP", "ProDesk 600", "Nina Persson", "Finance", "Windows 11", "2024-06-05", "2027-06-05", "In use", "Stockholm", 10200.00),

    # Servers (SRV-001 to SRV-003)
    ("SRV-001", "Server", "Dell", "PowerEdge R750", None, "IT", "Windows Server 2022", "2023-04-15", "2028-04-15", "In use", "Stockholm", 68500.00),
    ("SRV-002", "Server", "HPE", "ProLiant DL380", None, "IT", "Ubuntu Server 22.04", "2022-07-20", "2027-07-20", "In use", "Gothenburg", 72500.00),
    ("SRV-003", "Server", "Lenovo", "ThinkSystem SR650", None, "IT", "Windows Server 2019", "2020-02-10", "2025-02-10", "Under repair", "Stockholm", 61200.00),

    # Network devices (NET-001 to NET-003)
    ("NET-001", "Network device", "Cisco", "Catalyst 9200", None, "IT", None, "2023-06-12", "2028-06-12", "In use", "Stockholm", 24500.00),
    ("NET-002", "Network device", "Ubiquiti", "UniFi Dream Machine", None, "IT", None, "2024-01-20", "2027-01-20", "In use", "Gothenburg", 6500.00),
    ("NET-003", "Network device", "Cisco", "Meraki MR46", None, "IT", None, "2021-09-05", "2024-09-05", "In use", "Malmö", 8900.00),

    # Printers (PRN-001 to PRN-002)
    ("PRN-001", "Printer", "HP", "LaserJet Enterprise", None, "Finance", None, "2022-03-10", "2025-03-10", "In use", "Stockholm", 7200.00),
    ("PRN-002", "Printer", "Brother", "MFC-L8900CDW", None, "HR", None, "2023-12-01", "2026-12-01", "In use", "Gothenburg", 5800.00),

    # Mobile devices (MOB-001 to MOB-002)
    ("MOB-001", "Mobile device", "Apple", "iPhone 14", "Anna Svensson", "Finance", "iOS", "2023-09-15", "2025-09-15", "In use", "Stockholm", 11500.00),
    ("MOB-002", "Mobile device", "Samsung", "Galaxy S23", "Erik Johansson", "IT", "Android", "2023-04-20", "2025-04-20", "In use", "Stockholm", 9800.00),

        # Laptops (LAP-011 to LAP-020)
    ("LAP-011", "Laptop", "Dell", "Latitude 5450", "David Eriksson", "IT", "Windows 11", "2024-05-10", "2027-05-10", "In use", "Stockholm", 15100.00),
    ("LAP-012", "Laptop", "Lenovo", "ThinkPad T14 Gen 4", "Emma Wikström", "HR", "Windows 11", "2023-10-15", "2026-10-15", "In use", "Gothenburg", 16900.00),
    ("LAP-013", "Laptop", "HP", "EliteBook 860", "Niklas Larsson", "Sales", "Windows 11", "2022-04-20", "2025-04-20", "In use", "Malmö", 14700.00),
    ("LAP-014", "Laptop", "Dell", "Latitude 7440", "Sofia Berg", "Finance", "Windows 11", "2024-07-01", "2027-07-01", "In use", "Stockholm", 18200.00),
    ("LAP-015", "Laptop", "Apple", "MacBook Air M3", "Oscar Lind", "Marketing", "macOS", "2024-09-12", "2027-09-12", "In use", "Gothenburg", 17400.00),
    ("LAP-016", "Laptop", "Lenovo", "ThinkPad E15", None, "IT", "Windows 11", "2021-08-05", "2024-08-05", "In storage", "Stockholm", 9800.00),
    ("LAP-017", "Laptop", "HP", "ProBook 440", "Julia Sandström", "HR", "Windows 11", "2023-06-18", "2026-06-18", "In use", "Malmö", 11200.00),
    ("LAP-018", "Laptop", "Dell", "Latitude 5420", "Martin Ek", "Sales", "Windows 10", "2021-02-14", "2024-02-14", "Under repair", "Gothenburg", 12500.00),
    ("LAP-019", "Laptop", "Apple", "MacBook Pro 16", "Elin Nyström", "Management", "macOS", "2023-03-22", "2026-03-22", "In use", "Stockholm", 28900.00),
    ("LAP-020", "Laptop", "Lenovo", "ThinkPad X1 Carbon", "Filip Åberg", "Finance", "Windows 11", "2024-11-03", "2027-11-03", "In use", "Malmö", 19800.00),

    # Desktops (DES-006 to DES-008)
    ("DES-006", "Desktop", "Dell", "OptiPlex 7020", "Helena Fors", "IT", "Windows 11", "2024-02-10", "2027-02-10", "In use", "Stockholm", 11900.00),
    ("DES-007", "Desktop", "HP", "EliteDesk 800 G6", None, "Finance", "Windows 11", "2021-05-15", "2024-05-15", "In storage", "Gothenburg", 9200.00),
    ("DES-008", "Desktop", "Lenovo", "ThinkCentre M90", "Simon Dahl", "Sales", "Windows 11", "2023-12-05", "2026-12-05", "In use", "Malmö", 11400.00),

    # Servers (SRV-004 to SRV-005)
    ("SRV-004", "Server", "Dell", "PowerEdge R650", None, "IT", "Windows Server 2022", "2024-01-15", "2029-01-15", "In use", "Stockholm", 64200.00),
    ("SRV-005", "Server", "HPE", "ProLiant DL360", None, "IT", "Ubuntu Server 24.04", "2023-09-10", "2028-09-10", "In use", "Gothenburg", 59800.00),

    # Network devices (NET-004 to NET-006)
    ("NET-004", "Network device", "Cisco", "Catalyst 9300", None, "IT", None, "2024-03-18", "2029-03-18", "In use", "Stockholm", 31500.00),
    ("NET-005", "Network device", "Ubiquiti", "UniFi Switch Pro", None, "IT", None, "2022-10-22", "2025-10-22", "In use", "Malmö", 7800.00),
    ("NET-006", "Network device", "Cisco", "Meraki MX85", None, "IT", None, "2023-07-14", "2026-07-14", "Under repair", "Gothenburg", 18900.00),

    # Printers (PRN-003 to PRN-004)
    ("PRN-003", "Printer", "HP", "LaserJet Pro M404", None, "HR", None, "2021-12-01", "2024-12-01", "In use", "Stockholm", 4200.00),
    ("PRN-004", "Printer", "Brother", "HL-L9310CDW", None, "Finance", None, "2024-04-08", "2027-04-08", "In use", "Malmö", 6900.00),

    # Mobile devices (MOB-003 to MOB-007)
    ("MOB-003", "Mobile device", "Apple", "iPhone 15", "David Eriksson", "IT", "iOS", "2024-02-12", "2026-02-12", "In use", "Stockholm", 12900.00),
    ("MOB-004", "Mobile device", "Samsung", "Galaxy S24", "Emma Wikström", "HR", "Android", "2024-03-20", "2026-03-20", "In use", "Gothenburg", 11900.00),
    ("MOB-005", "Mobile device", "Apple", "iPhone 13", None, "Sales", "iOS", "2022-06-15", "2024-06-15", "In storage", "Malmö", 8900.00),
    ("MOB-006", "Mobile device", "Samsung", "Galaxy A54", "Martin Ek", "Sales", "Android", "2023-08-10", "2025-08-10", "In use", "Gothenburg", 5200.00),
    ("MOB-007", "Mobile device", "Apple", "iPhone 14", "Sofia Berg", "Finance", "iOS", "2023-10-05", "2025-10-05", "In use", "Stockholm", 10900.00)

]


# Clear existing records before updating DB with new records
connection.execute("DELETE FROM assets")

connection.executemany("""
    INSERT INTO assets (
        asset_name,
        asset_type,
        manufacturer,
        model,
        assigned_to,
        department,
        operating_system,
        purchase_date,
        warranty_expiry,
        asset_status,
        location,
        purchase_cost
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
""", assets)

connection.commit()

print(f"{len(assets)} assets inserted successfully.")

connection.close()