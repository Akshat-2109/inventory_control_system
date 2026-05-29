import csv
from faker import Faker
import os

# ===== CSV File Path =====
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, 'category.csv')

fake = Faker()
NUM_NEW_CATEGORIES = 10  # Number of new categories to generate

# ===== Read existing cids to avoid duplicates =====
existing_cids = set()
if os.path.exists(CSV_FILE):
    with open(CSV_FILE, 'r', newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if 'cid' in row:
                existing_cids.add(int(row['cid']))

# ===== Generate new categories =====
categories = []
max_cid = max(existing_cids) if existing_cids else 0

for i in range(1, NUM_NEW_CATEGORIES + 1):
    cid = max_cid + i
    name = fake.word().capitalize()
    categories.append({'cid': cid, 'name': name})

# ===== Write to CSV in append mode =====
file_exists = os.path.exists(CSV_FILE)
with open(CSV_FILE, 'a', newline='') as f:
    fieldnames = ['cid','name']
    writer = csv.DictWriter(f, fieldnames=fieldnames)

    # Write header only if file did not exist
    if not file_exists:
        writer.writeheader()

    for cat in categories:
        writer.writerow(cat)

print(f"{NUM_NEW_CATEGORIES} new categories added to {CSV_FILE}")