from tkinter import *
from tkinter import ttk, messagebox
import sqlite3
import csv
import os

# ===== Paths =====
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "ics.db")
CSV_FILE = os.path.join(BASE_DIR, 'supplier.csv')


# ===== CSV <-> DB Sync Functions =====
def load_csv_to_db(csv_file=CSV_FILE):
    if not os.path.exists(csv_file):
        return

    conn = sqlite3.connect(DB_PATH, timeout=10)
    cur = conn.cursor()

    # Create table if not exists
    cur.execute("""CREATE TABLE IF NOT EXISTS supplier(
                    sid INTEGER PRIMARY KEY,
                    name TEXT,
                    contact TEXT,
                    description TEXT
                )""")
    # Clear table
    cur.execute("DELETE FROM supplier")

    with open(csv_file, 'r', newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Use sid from CSV
            cur.execute("INSERT INTO supplier (sid, name, contact, description) VALUES (?,?,?,?)",
                        (int(row['sid']), row['name'], row['contact'], row['description']))

    conn.commit()
    conn.close()


def update_csv_from_db(csv_file=CSV_FILE):
    """Overwrite CSV with current DB supplier data"""
    conn = sqlite3.connect(DB_PATH, timeout=10)
    cur = conn.cursor()
    cur.execute("SELECT sid, name, contact, description FROM supplier")
    rows = cur.fetchall()
    conn.close()

    with open(csv_file, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['sid', 'name', 'contact', 'description'])
        writer.writeheader()
        for r in rows:
            writer.writerow({'sid': r[0], 'name': r[1], 'contact': r[2], 'description': r[3]})


class supplierClass:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1100x500+220+130")
        self.root.title("Inventory Control System | Supplier")
        self.root.config(bg="white")
        self.root.focus_force()

        # ===== Variables =====
        self.var_searchtxt = StringVar()
        self.var_sid = StringVar()
        self.var_name = StringVar()
        self.var_contact = StringVar()

        # ===== Title =====
        Label(self.root, text="Supplier Details",
              font=("goudy old style", 20, "bold"),
              bg="#0f4d7d", fg="white").place(x=50, y=10, width=1000, height=40)

        # ===== Search =====
        Label(self.root, text="Search by SID", bg="white",
              font=("goudy old style", 15)).place(x=700, y=80)
        Entry(self.root, textvariable=self.var_searchtxt, font=("goudy old style", 15),
              bg="lightyellow").place(x=820, y=80, width=140)
        Button(self.root, text="Search", command=self.search,
               font=("goudy old style", 15), bg="#4caf50", fg="white").place(x=980, y=79, width=100, height=28)

        # ===== Row 1 =====
        Label(self.root, text="SID", font=("goudy old style", 15), bg="white").place(x=50, y=80)
        Entry(self.root, textvariable=self.var_sid, font=("goudy old style", 15),
              bg="lightyellow").place(x=180, y=80, width=180)

        # ===== Row 2 =====
        Label(self.root, text="Name", font=("goudy old style", 15), bg="white").place(x=50, y=120)
        Entry(self.root, textvariable=self.var_name, font=("goudy old style", 15),
              bg="lightyellow").place(x=180, y=120, width=180)

        # ===== Row 3 =====
        Label(self.root, text="Contact", font=("goudy old style", 15), bg="white").place(x=50, y=160)
        Entry(self.root, textvariable=self.var_contact, font=("goudy old style", 15),
              bg="lightyellow").place(x=180, y=160, width=180)

        # ===== Row 4 =====
        Label(self.root, text="Description", font=("goudy old style", 15), bg="white").place(x=50, y=200)
        self.txt_desc = Text(self.root, font=("goudy old style", 15), bg="lightyellow")
        self.txt_desc.place(x=180, y=200, width=470, height=120)

        # ===== Buttons =====
        Button(self.root, text="Add", command=self.add,
               bg="#0f00e3", fg="white").place(x=180, y=370, width=110, height=35)
        Button(self.root, text="Update", command=self.update,
               bg="#07bede", fg="white").place(x=300, y=370, width=110, height=35)
        Button(self.root, text="Delete", command=self.delete,
               bg="#11f05b", fg="white").place(x=420, y=370, width=110, height=35)
        Button(self.root, text="Clear", command=self.clear,
               bg="#ea1616", fg="white").place(x=540, y=370, width=110, height=35)
        # ===== Table =====
        frame = Frame(self.root, bd=3, relief=RIDGE)
        frame.place(x=700, y=120, width=380, height=350)

        scrolly = Scrollbar(frame, orient=VERTICAL)
        self.supplierTable = ttk.Treeview(frame,
                                          columns=("sid", "name", "contact", "description"),
                                          yscrollcommand=scrolly.set)
        scrolly.pack(side=RIGHT, fill=Y)
        scrolly.config(command=self.supplierTable.yview)

        for col, text in zip(("sid", "name", "contact", "description"),
                             ("SID", "Name", "Contact", "Description")):
            self.supplierTable.heading(col, text=text)
            self.supplierTable.column(col, width=100 if col != "description" else 150)

        self.supplierTable["show"] = "headings"
        self.supplierTable.pack(fill=BOTH, expand=1)
        self.supplierTable.bind("<ButtonRelease-1>", self.get_data)

        # ===== Load CSV to DB + show table =====
        load_csv_to_db()
        self.show()

    # ===== Validation =====
    def validate(self):
        if self.var_name.get() == "":
            messagebox.showerror("Error", "Supplier name required")
            return False
        contact = self.var_contact.get()
        if not contact.isdigit() or len(contact) != 10:
            messagebox.showerror("Error", "Contact must be 10 digits")
            return False
        return True

    # ===== Add Supplier =====
    def add(self):
        if not self.validate(): return
        try:
            conn = sqlite3.connect(DB_PATH, timeout=10)
            cur = conn.cursor()
            cur.execute("INSERT INTO supplier (name, contact, description) VALUES (?,?,?)",
                        (self.var_name.get().strip(), self.var_contact.get().strip(),
                         self.txt_desc.get('1.0', END).strip()))
            conn.commit()
            conn.close()
            update_csv_from_db()
            messagebox.showinfo("Success","Supplier added successfully!")
            self.show()
            self.clear()
        except Exception as ex:
            messagebox.showerror("Error",f"Failed to add supplier: {str(ex)}")

    def show(self):
        conn = sqlite3.connect(DB_PATH, timeout=10)
        cur = conn.cursor()
        cur.execute("SELECT * FROM supplier")
        rows = cur.fetchall()
        self.supplierTable.delete(*self.supplierTable.get_children())
        for row in rows:
            self.supplierTable.insert("", END, values=row)
        conn.close()

    # ===== Get selected row =====
    def get_data(self, ev):
        selected = self.supplierTable.focus()
        if not selected: return
        row = self.supplierTable.item(selected)["values"]
        self.var_sid.set(row[0])
        self.var_name.set(row[1])
        self.var_contact.set(row[2])
        self.txt_desc.delete("1.0", END)
        self.txt_desc.insert(END, row[3])

    # ===== Update supplier =====
    def update(self):
        if self.var_sid.get() == "":
            messagebox.showerror("Error","Please select a supplier from the table first"); return
        if not self.validate(): return
        try:
            conn = sqlite3.connect(DB_PATH, timeout=10)
            cur = conn.cursor()
            cur.execute("UPDATE supplier SET name=?, contact=?, description=? WHERE sid=?",
                        (self.var_name.get().strip(), self.var_contact.get().strip(),
                         self.txt_desc.get('1.0', END).strip(), int(self.var_sid.get())))
            conn.commit()
            conn.close()
            update_csv_from_db()
            messagebox.showinfo("Success","Supplier updated successfully!")
            self.show()
            self.clear()
        except Exception as ex:
            messagebox.showerror("Error",f"Update failed: {str(ex)}")

    def delete(self):
        if self.var_sid.get() == "":
            messagebox.showerror("Error","Select a supplier from the table first"); return
        if not messagebox.askyesno("Confirm","Are you sure you want to delete this supplier?"): return
        try:
            conn = sqlite3.connect(DB_PATH, timeout=10)
            cur = conn.cursor()
            cur.execute("DELETE FROM supplier WHERE sid=?", (int(self.var_sid.get()),))
            conn.commit()
            conn.close()
            update_csv_from_db()
            messagebox.showinfo("Deleted","Supplier deleted successfully!")
            self.show()
            self.clear()
        except Exception as ex:
            messagebox.showerror("Error",f"Delete failed: {str(ex)}")

    def clear(self):
        self.var_sid.set("")
        self.var_name.set("")
        self.var_contact.set("")
        self.var_searchtxt.set("")
        self.txt_desc.delete("1.0", END)

    # ===== Search =====
    def search(self):
        if self.var_searchtxt.get() == "":
            messagebox.showerror("Error", "Enter SID to search")
            return
        conn = sqlite3.connect(DB_PATH, timeout=10)
        cur = conn.cursor()
        cur.execute("SELECT * FROM supplier WHERE sid=?", (self.var_searchtxt.get(),))
        row = cur.fetchone()
        self.supplierTable.delete(*self.supplierTable.get_children())
        if row: self.supplierTable.insert("", END, values=row)
        else: messagebox.showinfo("Info", "No record found")
        conn.close()


# ===== Run Program =====
if __name__ == "__main__":
    root = Tk()
    obj = supplierClass(root)
    root.mainloop()