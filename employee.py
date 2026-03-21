from tkinter import *
from tkinter import ttk, messagebox
import sqlite3
import csv
import os
import re
from datetime import datetime

# ===== Paths =====
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "ics.db")
CSV_FILE = os.path.join(BASE_DIR, 'employee.csv')


# ===== CSV ↔ DB sync =====
def load_csv_to_db(csv_file=CSV_FILE):
    """Load CSV into DB (refresh DB)"""
    if not os.path.exists(csv_file):
        return

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    # Create table if not exists
    cur.execute("""CREATE TABLE IF NOT EXISTS employee(
                    eid INTEGER PRIMARY KEY,
                    name TEXT,
                    email TEXT,
                    gender TEXT,
                    contact TEXT,
                    dob TEXT,
                    doj TEXT,
                    password TEXT,
                    utype TEXT,
                    address TEXT,
                    salary REAL
                )""")
    # Clear table
    cur.execute("DELETE FROM employee")

    with open(csv_file,'r',newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            cur.execute("""INSERT INTO employee (eid,name,email,gender,contact,dob,doj,password,utype,address,salary)
                        VALUES (?,?,?,?,?,?,?,?,?,?,?)""",
                        (int(row['eid']), row['name'], row['email'], row['gender'], row['contact'],
                         row['dob'], row['doj'], row['password'], row['utype'], row['address'], row['salary']))
    conn.commit()
    conn.close()


def update_csv_from_db(csv_file=CSV_FILE):
    """Overwrite CSV with current DB data"""
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT * FROM employee")
    rows = cur.fetchall()
    conn.close()

    with open(csv_file,'w',newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['eid','name','email','gender','contact','dob','doj','password','utype','address','salary'])
        writer.writeheader()
        for r in rows:
            writer.writerow({'eid': r[0],'name': r[1],'email': r[2],'gender': r[3],'contact': r[4],
                             'dob': r[5],'doj': r[6],'password': r[7],'utype': r[8],'address': r[9],'salary': r[10]})


# ===== Employee GUI =====
class employeeClass:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1200x550+200+130")
        self.root.title("Inventory Control System | Employee")
        self.root.config(bg="white")
        self.root.focus_force()

        # ===== Variables =====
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

        # ===== Search Frame =====
        SearchFrame = LabelFrame(self.root, text="Search Employee", font=("goudy old style", 12, "bold"),
                                 bd=2, relief=RIDGE, bg="white")
        SearchFrame.place(x=250, y=20, width=700, height=70)

        cmb_search = ttk.Combobox(SearchFrame, textvariable=self.var_searchby,
                                  values=("Select","eid","name","email","contact"), state="readonly",
                                  justify=CENTER, font=("goudy old style",15))
        cmb_search.place(x=10,y=10,width=180)
        cmb_search.current(0)

        txt_search = Entry(SearchFrame, textvariable=self.var_searchtxt, font=("goudy old style",15), bg="lightyellow")
        txt_search.place(x=200,y=10)

        Button(SearchFrame,text="Search",command=self.search,font=("goudy old style",15),
               bg="#4caf50",fg="white").place(x=410,y=9,width=150,height=30)

        # ===== Title =====
        Label(self.root,text="Employee Details",font=("goudy old style",15),
              bg="#0f4d7d",fg="white").place(x=50,y=100,width=1100)

        # ===== Input Fields =====
        Label(self.root,text="EID",font=("goudy old style",15),bg="white").place(x=50,y=150)
        Entry(self.root,textvariable=self.var_eid,font=("goudy old style",15),bg="lightyellow").place(x=150,y=150,width=180)

        Label(self.root,text="Name",font=("goudy old style",15),bg="white").place(x=50,y=190)
        Entry(self.root,textvariable=self.var_name,font=("goudy old style",15),bg="lightyellow").place(x=150,y=190,width=180)

        Label(self.root,text="Email",font=("goudy old style",15),bg="white").place(x=50,y=230)
        Entry(self.root,textvariable=self.var_email,font=("goudy old style",15),bg="lightyellow").place(x=150,y=230,width=180)

        Label(self.root,text="Gender",font=("goudy old style",15),bg="white").place(x=350,y=150)
        cmb_gender = ttk.Combobox(self.root, textvariable=self.var_gender, values=("Select","Male","Female","Other"),
                                  state="readonly", font=("goudy old style",15))
        cmb_gender.place(x=450,y=150,width=180)
        cmb_gender.current(0)

        Label(self.root,text="Contact",font=("goudy old style",15),bg="white").place(x=350,y=190)
        Entry(self.root,textvariable=self.var_contact,font=("goudy old style",15),bg="lightyellow").place(x=450,y=190,width=180)

        Label(self.root,text="D.O.B",font=("goudy old style",15),bg="white").place(x=350,y=230)
        Entry(self.root,textvariable=self.var_dob,font=("goudy old style",15),bg="lightyellow").place(x=450,y=230,width=180)

        Label(self.root,text="D.O.J",font=("goudy old style",15),bg="white").place(x=650,y=150)
        Entry(self.root,textvariable=self.var_doj,font=("goudy old style",15),bg="lightyellow").place(x=750,y=150,width=180)

        Label(self.root,text="Password",font=("goudy old style",15),bg="white").place(x=650,y=190)
        Entry(self.root,textvariable=self.var_pass,font=("goudy old style",15),bg="lightyellow").place(x=750,y=190,width=180)

        Label(self.root,text="User Type",font=("goudy old style",15),bg="white").place(x=650,y=230)
        cmb_utype = ttk.Combobox(self.root, textvariable=self.var_utype, values=("Admin","Employee"),
                                 state="readonly", font=("goudy old style",15))
        cmb_utype.place(x=750,y=230,width=180)
        cmb_utype.current(0)

        Label(self.root,text="Address",font=("goudy old style",15),bg="white").place(x=50,y=270)
        self.txt_address = Text(self.root,font=("goudy old style",15),bg="lightyellow")
        self.txt_address.place(x=150,y=270,width=300,height=60)

        Label(self.root,text="Salary",font=("goudy old style",15),bg="white").place(x=500,y=270)
        Entry(self.root,textvariable=self.var_salary,font=("goudy old style",15),bg="lightyellow").place(x=600,y=270,width=180)

        # ===== Buttons =====
        Button(self.root,text="Add",command=self.add,bg="#0f00e3",fg="white").place(x=500,y=350,width=110,height=35)
        Button(self.root,text="Update",command=self.update,bg="#07bede",fg="white").place(x=620,y=350,width=110,height=35)
        Button(self.root,text="Delete",command=self.delete,bg="#11f05b",fg="white").place(x=740,y=350,width=110,height=35)
        Button(self.root,text="Clear",command=self.clear,bg="#ea1616",fg="white").place(x=860,y=350,width=110,height=35)
        Button(self.root,text="Refresh CSV",command=self.refresh_csv,bg="#FFA500",fg="white").place(x=980,y=350,width=110,height=35)

        # ===== Employee Table =====
        frame = Frame(self.root,bd=3,relief=RIDGE)
        frame.place(x=50,y=400,width=1100,height=150)

        scrolly = Scrollbar(frame,orient=VERTICAL)
        scrollx = Scrollbar(frame,orient=HORIZONTAL)
        self.EmployeeTable = ttk.Treeview(frame,
                                          columns=("eid","name","email","gender","contact","dob","doj","pass","utype","address","salary"),
                                          yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
        scrolly.pack(side=RIGHT,fill=Y)
        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.config(command=self.EmployeeTable.yview)
        scrollx.config(command=self.EmployeeTable.xview)

        for col in ("eid","name","email","gender","contact","dob","doj","pass","utype","address","salary"):
            self.EmployeeTable.heading(col,text=col.upper())
            self.EmployeeTable.column(col,width=100)
        self.EmployeeTable["show"]="headings"
        self.EmployeeTable.pack(fill=BOTH,expand=1)
        self.EmployeeTable.bind("<ButtonRelease-1>",self.get_data)

        # ===== Load CSV → DB → GUI =====
        load_csv_to_db()
        self.show()


    # ===== Validation =====
    def validate(self):
        if self.var_name.get()=="":
            messagebox.showerror("Error","Name required"); return False
        if self.var_gender.get()=="Select":
            messagebox.showerror("Error","Select Gender"); return False
        if not self.var_contact.get().isdigit() or len(self.var_contact.get())!=10:
            messagebox.showerror("Error","Contact must be 10 digits"); return False
        email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        if self.var_email.get() and not re.match(email_pattern,self.var_email.get()):
            messagebox.showerror("Error","Invalid Email"); return False
        try: datetime.strptime(self.var_dob.get(), "%d-%m-%Y")
        except: messagebox.showerror("Error","DOB must be DD-MM-YYYY"); return False
        try: datetime.strptime(self.var_doj.get(), "%d-%m-%Y")
        except: messagebox.showerror("Error","DOJ must be DD-MM-YYYY"); return False
        if self.var_salary.get() and not self.var_salary.get().isdigit():
            messagebox.showerror("Error","Salary must be numeric"); return False
        return True

    # ===== Add Employee =====
    def add(self):
        if not self.validate(): return
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        # Auto-increment EID
        cur.execute("SELECT MAX(eid) FROM employee")
        max_eid = cur.fetchone()[0]
        new_eid = 1 if max_eid is None else max_eid + 1
        self.var_eid.set(str(new_eid))
        cur.execute("""INSERT INTO employee (eid,name,email,gender,contact,dob,doj,password,utype,address,salary)
                       VALUES (?,?,?,?,?,?,?,?,?,?,?)""",
                    (new_eid,self.var_name.get(),self.var_email.get(),self.var_gender.get(),
                     self.var_contact.get(),self.var_dob.get(),self.var_doj.get(),
                     self.var_pass.get(),self.var_utype.get(),self.txt_address.get('1.0',END).strip(),
                     self.var_salary.get()))
        conn.commit()
        conn.close()
        update_csv_from_db()
        self.show()
        self.clear()

    # ===== Show Table =====
    def show(self):
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FROM employee")
        rows = cur.fetchall()
        self.EmployeeTable.delete(*self.EmployeeTable.get_children())
        for row in rows:
            self.EmployeeTable.insert("",END,values=row)
        conn.close()

    # ===== Get Selected Row =====
    def get_data(self, ev):
        selected = self.EmployeeTable.focus()
        if not selected: return
        row = self.EmployeeTable.item(selected)["values"]
        self.var_eid.set(row[0])
        self.var_name.set(row[1])
        self.var_email.set(row[2])
        self.var_gender.set(row[3])
        self.var_contact.set(row[4])
        self.var_dob.set(row[5])
        self.var_doj.set(row[6])
        self.var_pass.set(row[7])
        self.var_utype.set(row[8])
        self.txt_address.delete("1.0",END)
        self.txt_address.insert(END,row[9])
        self.var_salary.set(row[10])

    # ===== Update Employee =====
    def update(self):
        if not self.validate(): return
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute("""UPDATE employee SET name=?,email=?,gender=?,contact=?,dob=?,doj=?,password=?,utype=?,address=?,salary=? WHERE eid=?""",
                    (self.var_name.get(),self.var_email.get(),self.var_gender.get(),
                     self.var_contact.get(),self.var_dob.get(),self.var_doj.get(),
                     self.var_pass.get(),self.var_utype.get(),self.txt_address.get('1.0',END).strip(),
                     self.var_salary.get(),self.var_eid.get()))
        conn.commit()
        conn.close()
        update_csv_from_db()
        self.show()
        self.clear()

    # ===== Delete Employee =====
    def delete(self):
        if self.var_eid.get()=="": messagebox.showerror("Error","Select employee"); return
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute("DELETE FROM employee WHERE eid=?",(self.var_eid.get(),))
        conn.commit()
        conn.close()
        update_csv_from_db()
        self.show()
        self.clear()

    # ===== Clear =====
    def clear(self):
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
        self.txt_address.delete("1.0",END)
        self.var_searchtxt.set("")
        self.var_searchby.set("Select")

    # ===== Refresh CSV =====
    def refresh_csv(self):
        load_csv_to_db()
        self.show()
        messagebox.showinfo("Refreshed","Employee table updated from CSV!")

    # ===== Search =====
    def search(self):
        if self.var_searchby.get()=="Select" or self.var_searchtxt.get()=="":
            messagebox.showerror("Error","Select search option and enter value"); return
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        query = f"SELECT * FROM employee WHERE {self.var_searchby.get()} LIKE ?"
        cur.execute(query,('%'+self.var_searchtxt.get()+'%',))
        rows = cur.fetchall()
        self.EmployeeTable.delete(*self.EmployeeTable.get_children())
        for row in rows: self.EmployeeTable.insert("",END,values=row)
        conn.close()


# ===== Run Program =====
if __name__=="__main__":
    root = Tk()
    obj = employeeClass(root)
    root.mainloop()