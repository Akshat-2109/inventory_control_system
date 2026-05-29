import csv
from faker import Faker
import os
import random

# ===== CSV File Path =====
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, 'employee.csv')

fake = Faker()

# Number of new employees to generate
NUM_NEW_EMPLOYEES = 20

# ===== Read existing EIDs to avoid duplicates =====
existing_eids = set()
if os.path.exists(CSV_FILE):
    with open(CSV_FILE, 'r', newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if 'eid' in row and row['eid'].isdigit():
                existing_eids.add(int(row['eid']))

# ===== Generate new employees =====
employees = []
max_eid = max(existing_eids) if existing_eids else 0

for i in range(1, NUM_NEW_EMPLOYEES + 1):
    eid = max_eid + i
    name = fake.name()
    email = fake.email()
    gender = random.choice(['Male', 'Female', 'Other'])
    contact = ''.join([str(random.randint(0, 9)) for _ in range(10)])
    dob = fake.date_of_birth(minimum_age=22, maximum_age=60).strftime('%d-%m-%Y')
    doj = fake.date_between(start_date='-5y', end_date='today').strftime('%d-%m-%Y')
    password = fake.password(length=8)
    utype = random.choice(['Admin', 'Employee'])
    address = fake.address().replace("\n", ", ")
    salary = round(random.randint(30000, 100000), 2)

    employees.append({
        'eid': eid,
        'name': name,
        'email': email,
        'gender': gender,
        'contact': contact,
        'dob': dob,
        'doj': doj,
        'password': password,
        'utype': utype,
        'address': address,
        'salary': salary
    })

# ===== Write to CSV in append mode =====
file_exists = os.path.exists(CSV_FILE)
with open(CSV_FILE, 'a', newline='') as f:
    fieldnames = ['eid','name','email','gender','contact','dob','doj','password','utype','address','salary']
    writer = csv.DictWriter(f, fieldnames=fieldnames)

    # Write header only if file did not exist
    if not file_exists:
        writer.writeheader()

    # Write new employee rows
    for emp in employees:
        writer.writerow(emp)

print(f"{NUM_NEW_EMPLOYEES} new employees added to {CSV_FILE}")