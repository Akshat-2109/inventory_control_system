from tkinter import *
from tkinter import ttk, messagebox
import sqlite3
import csv
import os
import re
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "ics.db")
CSV_FILE = os.path.join(BASE_DIR, 'employee.csv')


def load_csv_to_db(csv_file=CSV_FILE):
    if not os.path.exists(csv_file):
        return
    conn = sqlite3.connect(DB_PATH, timeout=10)
    cur = conn.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS employee(
                    eid INTEGER PRIMARY KEY,
                    name TEXT, email TEXT, gender TEXT, contact TEXT,
                    dob TEXT, doj TEXT, password TEXT, utype TEXT,
                    address TEXT, salary REAL)""")
    cur.execute("DELETE FROM employee")
    with open(csv_file, 'r', newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            cur.execute("""INSERT INTO employee VALUES (?,?,?,?,?,?,?,?,?,?,?)""",
                        (int(row['eid']), row['name'], row['email'], row['gender'],
                         row['contact'], row['dob'], row['doj'], row['password'],
                         row['utype'], row['address'], float(row['salary'] or 0)))
    conn.commit()
    conn.close()


def update_csv_from_db(csv_file=CSV_FILE):
    conn = sqlite3.connect(DB_PATH, timeout=10)
    cur = conn.cursor()
    cur.execute("SELECT * FROM employee")
    rows = cur.fetchall()
    conn.close()
    with open(csv_file, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['eid','name','email','gender','contact','dob','doj','password','utype','address','salary'])
        writer.writeheader()
        for r in rows:
            writer.writerow({'eid':r[0],'name':r[1],'email':r[2],'gender':r[3],'contact':r[4],
                             'dob':r[5],'doj':r[6],'password':r[7],'utype':r[8],'address':r[9],'salary':r[10]})


class employeeClass:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1200x580+200+100")
        self.root.title("Inventory Control System | Employee")
        self.root.config(bg="white")
        self.root.focus_force()
        self.is_editing = False  # track if row selected for update

        self.var_searchby = StringVar()
        self.var_searchtxt = StringVar()
        self.var_eid = StringVar()
        self.var_name = StringVar()
        self.var_email = StringVar()
        self.var_gender = StringVar()
        self.var_contact = StringVar()
        self.var_dob = StringVar()
        self.var_doj = StringVar()
        self.var_pass = StringVar()
        self.var_utype = StringVar()
        self.var_salary = StringVar()

        # Search Frame
        SearchFrame = LabelFrame(self.root, text="Search Employee",
                                 font=("goudy old style",12,"bold"), bd=2, relief=RIDGE, bg="white")
        SearchFrame.place(x=250, y=20, width=700, height=70)
        cmb_search = ttk.Combobox(SearchFrame, textvariable=self.var_searchby,
                                  values=("Select","eid","name","email","contact"),
                                  state="readonly", justify=CENTER, font=("goudy old style",15))
        cmb_search.place(x=10, y=10, width=180)
        cmb_search.current(0)
        Entry(SearchFrame, textvariable=self.var_searchtxt,
              font=("goudy old style",15), bg="lightyellow").place(x=200, y=10)
        Button(SearchFrame, text="Search", command=self.search,
               font=("goudy old style",15), bg="#4caf50", fg="white").place(x=410, y=9, width=150, height=30)
        Button(SearchFrame, text="Show All", command=self.show,
               font=("goudy old style",12), bg="#607d8b", fg="white").place(x=570, y=9, width=100, height=30)

        Label(self.root, text="Employee Details", font=("goudy old style",15),
              bg="#0f4d7d", fg="white").place(x=50, y=100, width=1100)

        # EID (read-only display, auto-set)
        Label(self.root, text="EID", font=("goudy old style",15), bg="white").place(x=50, y=150)
        self.eid_entry = Entry(self.root, textvariable=self.var_eid,
                               font=("goudy old style",15), bg="lightyellow")
        self.eid_entry.place(x=150, y=150, width=180)

        Label(self.root, text="Name*", font=("goudy old style",15), bg="white").place(x=50, y=190)
        Entry(self.root, textvariable=self.var_name,
              font=("goudy old style",15), bg="lightyellow").place(x=150, y=190, width=180)

        Label(self.root, text="Email", font=("goudy old style",15), bg="white").place(x=50, y=230)
        Entry(self.root, textvariable=self.var_email,
              font=("goudy old style",15), bg="lightyellow").place(x=150, y=230, width=180)

        Label(self.root, text="Gender*", font=("goudy old style",15), bg="white").place(x=350, y=150)
        cmb_gender = ttk.Combobox(self.root, textvariable=self.var_gender,
                                  values=("Select","Male","Female","Other"),
                                  state="readonly", font=("goudy old style",15))
        cmb_gender.place(x=450, y=150, width=180)
        cmb_gender.current(0)

        Label(self.root, text="Contact*", font=("goudy old style",15), bg="white").place(x=350, y=190)
        Entry(self.root, textvariable=self.var_contact,
              font=("goudy old style",15), bg="lightyellow").place(x=450, y=190, width=180)

        Label(self.root, text="D.O.B*", font=("goudy old style",15), bg="white").place(x=350, y=230)
        Entry(self.root, textvariable=self.var_dob,
              font=("goudy old style",15), bg="lightyellow").place(x=450, y=230, width=180)
        Label(self.root, text="(DD-MM-YYYY)", font=("goudy old style",10), bg="white", fg="gray").place(x=450, y=255)

        Label(self.root, text="D.O.J*", font=("goudy old style",15), bg="white").place(x=650, y=150)
        Entry(self.root, textvariable=self.var_doj,
              font=("goudy old style",15), bg="lightyellow").place(x=750, y=150, width=180)
        Label(self.root, text="(DD-MM-YYYY)", font=("goudy old style",10), bg="white", fg="gray").place(x=750, y=175)

        Label(self.root, text="Password*", font=("goudy old style",15), bg="white").place(x=650, y=200)
        Entry(self.root, textvariable=self.var_pass,
              font=("goudy old style",15), bg="lightyellow").place(x=750, y=200, width=180)

        Label(self.root, text="User Type*", font=("goudy old style",15), bg="white").place(x=650, y=240)
        cmb_utype = ttk.Combobox(self.root, textvariable=self.var_utype,
                                 values=("Admin","Employee"), state="readonly",
                                 font=("goudy old style",15))
        cmb_utype.place(x=750, y=240, width=180)
        cmb_utype.current(0)

        Label(self.root, text="Address", font=("goudy old style",15), bg="white").place(x=50, y=275)
        self.txt_address = Text(self.root, font=("goudy old style",13), bg="lightyellow")
        self.txt_address.place(x=150, y=275, width=300, height=55)

        Label(self.root, text="Salary", font=("goudy old style",15), bg="white").place(x=500, y=275)
        Entry(self.root, textvariable=self.var_salary,
              font=("goudy old style",15), bg="lightyellow").place(x=600, y=275, width=180)

        # Status label
        self.lbl_status = Label(self.root, text="Fill fields and click Add to add new employee",
                                font=("goudy old style",11), bg="white", fg="#0f4d7d")
        self.lbl_status.place(x=50, y=340)

        # Buttons
        Button(self.root, text="Add", command=self.add,
               bg="#0f00e3", fg="white", font=("goudy old style",13)).place(x=500, y=355, width=110, height=35)
        Button(self.root, text="Update", command=self.update,
               bg="#07bede", fg="white", font=("goudy old style",13)).place(x=620, y=355, width=110, height=35)
        Button(self.root, text="Delete", command=self.delete,
               bg="#e53935", fg="white", font=("goudy old style",13)).place(x=740, y=355, width=110, height=35)
        Button(self.root, text="Clear", command=self.clear,
               bg="#757575", fg="white", font=("goudy old style",13)).place(x=860, y=355, width=110, height=35)

        # Table
        frame = Frame(self.root, bd=3, relief=RIDGE)
        frame.place(x=50, y=405, width=1100, height=160)
        scrolly = Scrollbar(frame, orient=VERTICAL)
        scrollx = Scrollbar(frame, orient=HORIZONTAL)
        self.EmployeeTable = ttk.Treeview(frame,
            columns=("eid","name","email","gender","contact","dob","doj","pass","utype","address","salary"),
            yscrollcommand=scrolly.set, xscrollcommand=scrollx.set)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.config(command=self.EmployeeTable.yview)
        scrollx.config(command=self.EmployeeTable.xview)
        for col in ("eid","name","email","gender","contact","dob","doj","pass","utype","address","salary"):
            self.EmployeeTable.heading(col, text=col.upper())
            self.EmployeeTable.column(col, width=100)
        self.EmployeeTable["show"] = "headings"
        self.EmployeeTable.pack(fill=BOTH, expand=1)
        self.EmployeeTable.bind("<ButtonRelease-1>", self.get_data)

        load_csv_to_db()
        self.show()

    def validate(self):
        if self.var_name.get().strip() == "":
            messagebox.showerror("Error", "Name is required", parent=self.root); return False
        if self.var_gender.get() == "Select":
            messagebox.showerror("Error", "Please select Gender", parent=self.root); return False
        if not self.var_contact.get().strip().isdigit() or len(self.var_contact.get().strip()) != 10:
            messagebox.showerror("Error", "Contact must be exactly 10 digits", parent=self.root); return False
        if self.var_email.get().strip():
            if not re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', self.var_email.get().strip()):
                messagebox.showerror("Error", "Invalid email address", parent=self.root); return False
        if self.var_dob.get().strip():
            try: datetime.strptime(self.var_dob.get().strip(), "%d-%m-%Y")
            except: messagebox.showerror("Error", "D.O.B must be in DD-MM-YYYY format", parent=self.root); return False
        if self.var_doj.get().strip():
            try: datetime.strptime(self.var_doj.get().strip(), "%d-%m-%Y")
            except: messagebox.showerror("Error", "D.O.J must be in DD-MM-YYYY format", parent=self.root); return False
        if self.var_salary.get().strip():
            try: float(self.var_salary.get().strip())
            except: messagebox.showerror("Error", "Salary must be a valid number (e.g. 45000 or 45000.50)", parent=self.root); return False
        if self.var_pass.get().strip() == "":
            messagebox.showerror("Error", "Password is required", parent=self.root); return False
        return True

    def add(self):
        if not self.validate(): return
        # Use entered EID if provided, else auto-generate
        eid_val = self.var_eid.get().strip()
        if eid_val != "":
            if not eid_val.isdigit():
                messagebox.showerror("Error", "EID must be a number", parent=self.root); return
            new_eid = int(eid_val)
        else:
            new_eid = None
        try:
            conn = sqlite3.connect(DB_PATH, timeout=10)
            cur = conn.cursor()
            if new_eid is None:
                cur.execute("SELECT MAX(eid) FROM employee")
                max_eid = cur.fetchone()[0]
                new_eid = 1 if max_eid is None else max_eid + 1
            # Check duplicate EID
            cur.execute("SELECT eid FROM employee WHERE eid=?", (new_eid,))
            if cur.fetchone():
                messagebox.showerror("Error", f"EID {new_eid} already exists. Use a different EID.", parent=self.root)
                conn.close(); return
            salary = float(self.var_salary.get().strip()) if self.var_salary.get().strip() else 0.0
            cur.execute("""INSERT INTO employee (eid,name,email,gender,contact,dob,doj,password,utype,address,salary)
                           VALUES (?,?,?,?,?,?,?,?,?,?,?)""",
                        (new_eid, self.var_name.get().strip(), self.var_email.get().strip(),
                         self.var_gender.get(), self.var_contact.get().strip(),
                         self.var_dob.get().strip(), self.var_doj.get().strip(),
                         self.var_pass.get().strip(), self.var_utype.get(),
                         self.txt_address.get('1.0', END).strip(), salary))
            conn.commit()
            conn.close()
            update_csv_from_db()
            messagebox.showinfo("Success", f"Employee added successfully! EID: {new_eid}", parent=self.root)
            self.show()
            self.clear()
        except Exception as ex:
            messagebox.showerror("Error", f"Failed to add employee: {str(ex)}", parent=self.root)

    def show(self):
        try:
            conn = sqlite3.connect(DB_PATH, timeout=10)
            cur = conn.cursor()
            cur.execute("SELECT * FROM employee")
            rows = cur.fetchall()
            self.EmployeeTable.delete(*self.EmployeeTable.get_children())
            for row in rows:
                self.EmployeeTable.insert("", END, values=row)
            conn.close()
        except Exception as ex:
            messagebox.showerror("Error", f"Could not load data: {str(ex)}", parent=self.root)

    def get_data(self, ev):
        selected = self.EmployeeTable.focus()
        if not selected: return
        row = self.EmployeeTable.item(selected)["values"]
        if not row: return
        self.is_editing = True
        self.var_eid.set(row[0])
        self.var_name.set(row[1])
        self.var_email.set(row[2])
        self.var_gender.set(row[3])
        self.var_contact.set(row[4])
        self.var_dob.set(row[5])
        self.var_doj.set(row[6])
        self.var_pass.set(row[7])
        self.var_utype.set(row[8])
        self.txt_address.delete("1.0", END)
        self.txt_address.insert(END, row[9] if row[9] else "")
        self.var_salary.set(row[10])
        self.lbl_status.config(text=f"Editing EID {row[0]} — modify fields and click Update", fg="#e65100")

    def update(self):
        if not self.is_editing or self.var_eid.get() == "":
            messagebox.showerror("Error", "Please click on a row in the table first to select an employee", parent=self.root)
            return
        if not self.validate(): return
        try:
            conn = sqlite3.connect(DB_PATH, timeout=10)
            cur = conn.cursor()
            salary = float(self.var_salary.get().strip()) if self.var_salary.get().strip() else 0.0
            cur.execute("""UPDATE employee SET name=?,email=?,gender=?,contact=?,dob=?,doj=?,
                           password=?,utype=?,address=?,salary=? WHERE eid=?""",
                        (self.var_name.get().strip(), self.var_email.get().strip(),
                         self.var_gender.get(), self.var_contact.get().strip(),
                         self.var_dob.get().strip(), self.var_doj.get().strip(),
                         self.var_pass.get().strip(), self.var_utype.get(),
                         self.txt_address.get('1.0', END).strip(), salary,
                         int(self.var_eid.get())))
            conn.commit()
            conn.close()
            update_csv_from_db()
            messagebox.showinfo("Success", "Employee updated successfully!", parent=self.root)
            self.show()
            self.clear()
        except Exception as ex:
            messagebox.showerror("Error", f"Update failed: {str(ex)}", parent=self.root)

    def delete(self):
        if not self.is_editing or self.var_eid.get() == "":
            messagebox.showerror("Error", "Please select an employee from the table first", parent=self.root)
            return
        confirm = messagebox.askyesno("Confirm Delete",
                                      f"Are you sure you want to delete employee EID {self.var_eid.get()}?",
                                      parent=self.root)
        if not confirm: return
        try:
            conn = sqlite3.connect(DB_PATH, timeout=10)
            cur = conn.cursor()
            cur.execute("DELETE FROM employee WHERE eid=?", (int(self.var_eid.get()),))
            conn.commit()
            conn.close()
            update_csv_from_db()
            messagebox.showinfo("Deleted", "Employee deleted successfully!", parent=self.root)
            self.show()
            self.clear()
        except Exception as ex:
            messagebox.showerror("Error", f"Delete failed: {str(ex)}", parent=self.root)

    def clear(self):
        self.is_editing = False
        self.var_eid.set("")
        self.var_name.set("")
        self.var_email.set("")
        self.var_gender.set("Select")
        self.var_contact.set("")
        self.var_dob.set("")
        self.var_doj.set("")
        self.var_pass.set("")
        self.var_utype.set("Admin")
        self.var_salary.set("")
        self.txt_address.delete("1.0", END)
        self.var_searchtxt.set("")
        self.var_searchby.set("Select")
        self.lbl_status.config(text="Fill fields and click Add to add new employee", fg="#0f4d7d")

    def search(self):
        if self.var_searchby.get() == "Select" or self.var_searchtxt.get().strip() == "":
            messagebox.showerror("Error", "Select a search field and enter a search value", parent=self.root)
            return
        try:
            conn = sqlite3.connect(DB_PATH, timeout=10)
            cur = conn.cursor()
            cur.execute(f"SELECT * FROM employee WHERE {self.var_searchby.get()} LIKE ?",
                        ('%' + self.var_searchtxt.get().strip() + '%',))
            rows = cur.fetchall()
            self.EmployeeTable.delete(*self.EmployeeTable.get_children())
            if rows:
                for row in rows:
                    self.EmployeeTable.insert("", END, values=row)
            else:
                messagebox.showinfo("Not Found", "No matching employee found", parent=self.root)
            conn.close()
        except Exception as ex:
            messagebox.showerror("Error", f"Search failed: {str(ex)}", parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = employeeClass(root)
    root.mainloop()
