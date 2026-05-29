import csv
from faker import Faker
import os

# ===== CSV File Path =====
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, 'supplier.csv')

fake = Faker()

# Number of new suppliers to generate
NUM_NEW_SUPPLIERS = 20

# ===== Read existing SIDs to avoid duplicates =====
existing_sids = set()
if os.path.exists(CSV_FILE):
    with open(CSV_FILE, 'r', newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if 'sid' in row:
                existing_sids.add(int(row['sid']))

# ===== Generate new suppliers =====
suppliers = []
max_sid = max(existing_sids) if existing_sids else 0

for i in range(1, NUM_NEW_SUPPLIERS + 1):
    sid = max_sid + i
    name = fake.company()
    contact = fake.phone_number()[:10]  # 10 digits
    description = fake.catch_phrase()
    suppliers.append({'sid': sid, 'name': name, 'contact': contact, 'description': description})

# ===== Write to CSV in append mode =====
file_exists = os.path.exists(CSV_FILE)

with open(CSV_FILE, 'a', newline='') as f:
    fieldnames = ['sid', 'name', 'contact', 'description']
    writer = csv.DictWriter(f, fieldnames=fieldnames)

    # Write header only if file did not exist
    if not file_exists:
        writer.writeheader()

    # Write new supplier rows
    for s in suppliers:
        writer.writerow(s)

print(f"{NUM_NEW_SUPPLIERS} new suppliers added to {CSV_FILE}")