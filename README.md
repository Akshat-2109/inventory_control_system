# Inventory Control System

A desktop-based Inventory Control System developed using Python, Tkinter, SQLite, and MySQL concepts for managing products, suppliers, employees, billing, and sales operations efficiently.

This project provides a complete graphical user interface (GUI) for inventory management with authentication, dashboard analytics, product handling, supplier management, employee management, and billing generation.

---

# Features

## Authentication System

* Secure login interface for employees and administrators
* Separate access for Admin and Employee users
* Password handling using hashing concepts
* Employee ID based authentication

## Dashboard Management

* Interactive admin dashboard
* Overview of:

  * Total employees
  * Total suppliers
  * Total products
  * Total sales
  * Inventory statistics

## Product Management

* Add new products
* Update existing product details
* Delete products
* Search products
* Product category management
* Product stock handling

## Employee Management

* Add employees
* Update employee details
* Delete employee records
* Employee role management

## Supplier Management

* Manage supplier information
* Add, update, delete suppliers
* Store supplier contact details

## Billing System

* Generate customer bills
* Add products to cart
* Automatic total calculation
* Bill generation and storage
* Invoice text file generation

## Sales Management

* Track sales records
* Maintain billing history
* Store generated bills

## Database Integration

* SQLite database support
* Structured database handling
* Persistent inventory records

## GUI-Based Application

* User-friendly Tkinter interface
* Responsive desktop application
* Image-based modern UI design

---

# Technologies Used

| Technology   | Purpose                   |
| ------------ | ------------------------- |
| Python       | Core programming language |
| Tkinter      | GUI development           |
| SQLite3      | Database management       |
| PIL (Pillow) | Image processing          |
| CSV          | Data storage/export       |
| OS Module    | File handling             |
| Hashlib      | Password hashing          |
| Subprocess   | Module navigation         |

---

# Project Structure

```bash
Inventory_control_system/
│
├── bill/                       # Generated bill files
│
├── images/                     # GUI images and assets
│
├── billing.py                  # Billing system
├── category.py                 # Category management
├── dashboard.py                # Admin dashboard
├── employee.py                 # Employee management
├── login.py                    # Authentication system
├── product.py                  # Product management
├── sales.py                    # Sales management
├── supplier.py                 # Supplier management
│
├── create_db.py                # Database creation script
│
├── category.csv                # Category dataset
├── employee.csv                # Employee dataset
├── product.csv                 # Product dataset
├── supplier.csv                # Supplier dataset
│
├── inventory.db                # Inventory database
├── ics.db                      # Main SQLite database
├── users.db                    # User database
│
└── README.md
```

---

# System Modules

## 1. Login Module

The login module authenticates users based on Employee ID and Password. Depending on the user type:

* Admin users are redirected to the dashboard
* Employees are redirected to the billing system

## 2. Dashboard Module

The dashboard provides a complete overview of inventory operations including employees, products, suppliers, and sales.

## 3. Product Module

Allows inventory managers to:

* Maintain product records
* Manage stock
* Search products
* Update pricing and quantity

## 4. Employee Module

Handles employee registration and management with role-based functionality.

## 5. Supplier Module

Stores and manages supplier information for inventory procurement.

## 6. Billing Module

Generates bills dynamically and stores invoice files inside the `bill/` folder.

## 7. Sales Module

Tracks all completed transactions and maintains sales history.

---

# Installation Guide

## Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/inventory-control-system.git
```

## Step 2: Navigate to Project Folder

```bash
cd inventory-control-system
```

## Step 3: Install Required Libraries

```bash
pip install pillow
```

## Step 4: Run the Application

```bash
python login.py
```

---

# Database Setup

The project uses SQLite databases:

* `ics.db`
* `inventory.db`
* `users.db`

To create the database manually:

```bash
python create_db.py
```

---

# Screens Included

* Login Window
* Dashboard Window
* Employee Management Window
* Product Management Window
* Supplier Management Window
* Billing Interface
* Sales Window

---

# Key Functionalities

## Inventory Tracking

The system continuously manages available stock and updates quantities after every sale.

## Bill Generation

Bills are automatically generated and stored in text format for future reference.

## Data Persistence

All records are stored in SQLite databases for permanent storage.

## GUI Navigation

Different modules are connected using subprocess handling and Tkinter windows.

---

# Security Features

* Password-based authentication
* Role-based access
* SQLite database protection
* Hashing concepts for password handling

---

# Future Improvements

* Email-based password recovery
* Barcode scanner integration
* PDF invoice generation
* Advanced analytics dashboard
* Cloud database support
* Multi-user network support
* GST invoice support
* Export reports to Excel/PDF

---

# Learning Outcomes

This project demonstrates practical implementation of:

* Object-Oriented Programming in Python
* GUI development using Tkinter
* Database connectivity using SQLite
* CRUD operations
* File handling
* Authentication systems
* Inventory management logic
* Billing and sales systems

---

# Use Cases

This system can be used for:

* Retail shops
* Small businesses
* Grocery stores
* Inventory warehouses
* Stationery shops
* Local inventory management systems

---

# Author

**Akshat Jain**

Developed as a Python Desktop Application project for inventory and billing management.

---

# License

This project is developed for educational and learning purposes.

---

# Conclusion

The Inventory Control System is a complete desktop application that simplifies inventory handling, employee management, supplier tracking, billing, and sales operations through a user-friendly graphical interface. The project showcases strong concepts of Python GUI development, database management, and real-world business automation.
