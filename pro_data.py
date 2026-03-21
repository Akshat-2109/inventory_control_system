import csv
import os
import random
from faker import Faker

fake = Faker()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, 'product.csv')
CATEGORY_FILE = os.path.join(BASE_DIR, 'category.csv')
SUPPLIER_FILE = os.path.join(BASE_DIR, 'supplier.csv')

NUM_PRODUCTS = 20  # number of fake products to generate

# ===== Load existing category_ids and supplier_ids =====
category_ids = []
if os.path.exists(CATEGORY_FILE):
    with open(CATEGORY_FILE,'r') as f:
        reader = csv.DictReader(f)
        category_ids = [int(row['cid']) for row in reader]

supplier_ids = []
if os.path.exists(SUPPLIER_FILE):
    with open(SUPPLIER_FILE,'r') as f:
        reader = csv.DictReader(f)
        supplier_ids = [int(row['sid']) for row in reader]

if not category_ids or not supplier_ids:
    print("Category or Supplier CSV missing or empty. Cannot generate products.")
    exit()

# ===== Read existing product IDs =====
existing_pids = set()
if os.path.exists(CSV_FILE):
    with open(CSV_FILE,'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if 'pid' in row and row['pid'].isdigit():
                existing_pids.add(int(row['pid']))

max_pid = max(existing_pids) if existing_pids else 0

# ===== Generate products =====
products = []
for i in range(1, NUM_PRODUCTS+1):
    pid = max_pid + i
    category_id = random.choice(category_ids)
    supplier_id = random.choice(supplier_ids)
    name = fake.word().capitalize() + " " + fake.word().capitalize()
    price = round(random.uniform(50,500),2)
    qty = random.randint(1,100)
    status = random.choice(['Active','Inactive'])
    products.append({
        'pid': pid,
        'category_id': category_id,
        'supplier_id': supplier_id,
        'name': name,
        'price': price,
        'qty': qty,
        'status': status
    })

# ===== Write to CSV in append mode =====
file_exists = os.path.exists(CSV_FILE)
with open(CSV_FILE,'a',newline='') as f:
    fieldnames = ['pid','category_id','supplier_id','name','price','qty','status']
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    if not file_exists:
        writer.writeheader()
    for p in products:
        writer.writerow(p)

print(f"{NUM_PRODUCTS} new products added to {CSV_FILE}")