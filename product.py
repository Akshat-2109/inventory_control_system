from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import sqlite3
import os
import csv

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PRODUCT_CSV = os.path.join(BASE_DIR,'product.csv')
DB_PATH = os.path.join(BASE_DIR,'ics.db')

def load_product_csv():
    """Load CSV into DB"""
    if not os.path.exists(PRODUCT_CSV):
        return
    conn = sqlite3.connect(DB_PATH, timeout=10)
    cur = conn.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS product(
                        pid INTEGER PRIMARY KEY,
                        category_id INTEGER,
                        supplier_id INTEGER,
                        name TEXT,
                        price REAL,
                        qty INTEGER,
                        status TEXT
                    )""")
    cur.execute("DELETE FROM product")  # clear DB table
    with open(PRODUCT_CSV,'r',newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            cur.execute("""INSERT INTO product
                        (pid,category_id,supplier_id,name,price,qty,status)
                        VALUES (?,?,?,?,?,?,?)""",
                        (int(row['pid']), int(row['category_id']), int(row['supplier_id']),
                         row['name'], row['price'], row['qty'], row['status']))
    conn.commit()
    conn.close()

def update_product_csv():
    """Update CSV from DB"""
    conn = sqlite3.connect(DB_PATH, timeout=10)
    cur = conn.cursor()
    cur.execute("SELECT * FROM product")
    rows = cur.fetchall()
    conn.close()
    with open(PRODUCT_CSV,'w',newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['pid','category_id','supplier_id','name','price','qty','status'])
        writer.writeheader()
        for r in rows:
            writer.writerow({
                'pid':r[0],
                'category_id':r[1],
                'supplier_id':r[2],
                'name':r[3],
                'price':r[4],
                'qty':r[5],
                'status':r[6]
            })

class productclass:

    def __init__(self, root):

        self.root = root
        self.root.geometry("1100x500+220+130")
        self.root.title("Inventory Control System | Product")
        self.root.config(bg="white")
        self.root.focus_force()

        # ================= Variables =================
        self.var_searchby=StringVar()
        self.var_searchtxt=StringVar()

        self.var_pid=StringVar()
        self.var_cat=StringVar()
        self.var_supplier=StringVar()
        self.var_pname=StringVar()
        self.var_price=StringVar()
        self.var_quantity=StringVar()
        self.var_status=StringVar()

        self.cat_list=[]
        self.sup_list=[]

        self.fetch_cat_sup()
        load_product_csv()

        # ================= Product Frame =================
        product_frame=Frame(self.root,bd=2,relief=RIDGE,bg="white")
        product_frame.place(x=10,y=10,width=450,height=480)

        title=Label(product_frame,text="Manage Product Details",
        font=("goudy old style",18),bg="#1003c9",fg="white")
        title.pack(side=TOP,fill=X)

        Label(product_frame,text="Category",font=("goudy old style",18),bg="white").place(x=30,y=60)
        Label(product_frame,text="Supplier",font=("goudy old style",18),bg="white").place(x=30,y=110)
        Label(product_frame,text="Name",font=("goudy old style",18),bg="white").place(x=30,y=160)
        Label(product_frame,text="Price",font=("goudy old style",18),bg="white").place(x=30,y=210)
        Label(product_frame,text="Quantity",font=("goudy old style",18),bg="white").place(x=30,y=260)
        Label(product_frame,text="Status",font=("goudy old style",18),bg="white").place(x=30,y=310)

        cmb_category=ttk.Combobox(product_frame,textvariable=self.var_cat,
        values=self.cat_list,state="readonly",font=("goudy old style",15))
        cmb_category.place(x=150,y=60,width=200)
        cmb_category.current(0)

        cmb_supplier=ttk.Combobox(product_frame,textvariable=self.var_supplier,
        values=self.sup_list,state="readonly",font=("goudy old style",15))
        cmb_supplier.place(x=150,y=110,width=200)
        cmb_supplier.current(0)

        Entry(product_frame,textvariable=self.var_pname,
        font=("goudy old style",15),bg="lightyellow").place(x=150,y=160,width=200)

        Entry(product_frame,textvariable=self.var_price,
        font=("goudy old style",15),bg="lightyellow").place(x=150,y=210,width=200)

        Entry(product_frame,textvariable=self.var_quantity,
        font=("goudy old style",15),bg="lightyellow").place(x=150,y=260,width=200)

        cmb_status=ttk.Combobox(product_frame,textvariable=self.var_status,
        values=("Active","InActive"),state="readonly",
        font=("goudy old style",15))
        cmb_status.place(x=150,y=310,width=200)
        cmb_status.current(0)

        # ================= Buttons =================
        Button(product_frame,text="Save",command=self.add,
        font=("goudy old style",15),bg="#0f00e3",fg="white").place(x=10,y=400,width=100,height=40)

        Button(product_frame,text="Update",command=self.update,
        font=("goudy old style",15),bg="#07bede",fg="white").place(x=120,y=400,width=100,height=40)

        Button(product_frame,text="Delete",command=self.delete,
        font=("goudy old style",15),bg="#11f05b").place(x=230,y=400,width=100,height=40)

        Button(product_frame,text="Clear",command=self.clear,
        font=("goudy old style",15),bg="#ea1616",fg="white").place(x=340,y=400,width=100,height=40)

        # ================= Search Frame =================
        SearchFrame=LabelFrame(self.root,text="Search Product",
        font=("goudy old style",12,"bold"),bd=2,relief=RIDGE,bg="white")
        SearchFrame.place(x=480,y=10,width=600,height=80)

        cmb_search=ttk.Combobox(SearchFrame,textvariable=self.var_searchby,
        values=("Select","Category","Supplier","Name"),state="readonly")
        cmb_search.place(x=10,y=10,width=180)
        cmb_search.current(0)

        Entry(SearchFrame,textvariable=self.var_searchtxt,
        font=("goudy old style",15),bg="lightyellow").place(x=200,y=10)

        Button(SearchFrame,text="Search",command=self.search,
        font=("goudy old style",15),bg="#4caf50",fg="white").place(x=430,y=9,width=150,height=30)

        # ================= Table =================
        p_frame=Frame(self.root,bd=3,relief=RIDGE)
        p_frame.place(x=480,y=100,width=600,height=390)

        scrolly=Scrollbar(p_frame,orient=VERTICAL)

        self.ProductTable=ttk.Treeview(p_frame,
        columns=("pid","Category","Supplier","Name","price","qty","status"),
        yscrollcommand=scrolly.set)

        scrolly.pack(side=RIGHT,fill=Y)
        scrolly.config(command=self.ProductTable.yview)

        self.ProductTable.heading("pid",text="P ID")
        self.ProductTable.heading("Category",text="Category")
        self.ProductTable.heading("Supplier",text="Supplier")
        self.ProductTable.heading("Name",text="Name")
        self.ProductTable.heading("price",text="Price")
        self.ProductTable.heading("qty",text="QTY")
        self.ProductTable.heading("status",text="Status")

        self.ProductTable["show"]="headings"

        for col in ("pid","Category","Supplier","Name","price","qty","status"):
            self.ProductTable.column(col,width=90)

        self.ProductTable.pack(fill=BOTH,expand=1)
        self.ProductTable.bind("<ButtonRelease-1>",self.get_data)

        self.show()

    # ================= Fetch Category & Supplier =================
    def fetch_cat_sup(self):

        self.cat_list=["Select"]
        self.sup_list=["Select"]

        con=sqlite3.connect(DB_PATH, timeout=10)
        cur=con.cursor()

        cur.execute("SELECT name FROM category")
        for row in cur.fetchall():
            self.cat_list.append(row[0])

        cur.execute("SELECT name FROM supplier")
        for row in cur.fetchall():
            self.sup_list.append(row[0])

        con.close()

    # ================= Validation =================
    def validate(self):

        if self.var_cat.get()=="Select":
            messagebox.showerror("Error","Select Category")
            return False

        if self.var_supplier.get()=="Select":
            messagebox.showerror("Error","Select Supplier")
            return False

        if self.var_pname.get()=="":
            messagebox.showerror("Error","Enter Product Name")
            return False

        try:
            float(self.var_price.get())
        except ValueError:
            messagebox.showerror("Error","Price must be a valid number")
            return False

        if not self.var_quantity.get().isdigit():
            messagebox.showerror("Error","Quantity must be numeric")
            return False

        return True

    # ================= Add =================
    def add(self):

        if not self.validate():
            return

        con=sqlite3.connect("ics.db", timeout=10)
        cur=con.cursor()

        cur.execute("SELECT * FROM product WHERE Name=?",(self.var_pname.get(),))

        if cur.fetchone():
            messagebox.showerror("Error","Product already exists")
        else:

            # Get category_id
            cur.execute("SELECT cid FROM category WHERE name=?",(self.var_cat.get(),))
            cat_id_row = cur.fetchone()
            if not cat_id_row:
                messagebox.showerror("Error","Selected category not found in DB")
                return
            cat_id = cat_id_row[0]

            # Get supplier_id
            cur.execute("SELECT sid FROM supplier WHERE name=?",(self.var_supplier.get(),))
            sup_id_row = cur.fetchone()
            if not sup_id_row:
                messagebox.showerror("Error","Selected supplier not found in DB")
                return
            sup_id = sup_id_row[0]

            # Insert into DB
            cur.execute("""
            INSERT INTO product
            (category_id,supplier_id,name,price,qty,status)
            VALUES (?,?,?,?,?,?)
            """, (cat_id, sup_id, self.var_pname.get(), self.var_price.get(), self.var_quantity.get(), self.var_status.get()))

            con.commit()
            # Update CSV File
            update_product_csv()
            messagebox.showinfo("Success","Product Added Successfully")
            self.show()
            self.clear()

        con.close()

    # ================= Show =================
    def show(self):

        con=sqlite3.connect("ics.db", timeout=10)
        cur=con.cursor()

        cur.execute("SELECT * FROM product")

        rows=cur.fetchall()

        self.ProductTable.delete(*self.ProductTable.get_children())

        for row in rows:
            self.ProductTable.insert('',END,values=row)

        con.close()

    # ================= Get Data =================
    def get_data(self,ev):

        selected=self.ProductTable.focus()

        if not selected:
            return

        row=self.ProductTable.item(selected)["values"]

        if not row:
            return

        self.var_pid.set(row[0])
        self.var_pname.set(row[3])
        self.var_price.set(row[4])
        self.var_quantity.set(row[5])
        self.var_status.set(row[6])

        # Look up category and supplier names from IDs
        try:
            con = sqlite3.connect(DB_PATH, timeout=10)
            cur = con.cursor()
            cur.execute("SELECT name FROM category WHERE cid=?", (row[1],))
            cat = cur.fetchone()
            if cat: self.var_cat.set(cat[0])

            cur.execute("SELECT name FROM supplier WHERE sid=?", (row[2],))
            sup = cur.fetchone()
            if sup: self.var_supplier.set(sup[0])
            con.close()
        except:
            pass

    # ================= Update =================
    def update(self):

        if self.var_pid.get()=="":
            messagebox.showerror("Error","Select product from table first")
            return

        if not self.validate():
            return

        try:
            con=sqlite3.connect(DB_PATH, timeout=10)
            cur=con.cursor()

            # Get category_id
            cur.execute("SELECT cid FROM category WHERE name=?",(self.var_cat.get(),))
            cat_id_row = cur.fetchone()
            if not cat_id_row:
                messagebox.showerror("Error","Selected category not found in DB")
                con.close(); return
            cat_id = cat_id_row[0]

            # Get supplier_id
            cur.execute("SELECT sid FROM supplier WHERE name=?",(self.var_supplier.get(),))
            sup_id_row = cur.fetchone()
            if not sup_id_row:
                messagebox.showerror("Error","Selected supplier not found in DB")
                con.close(); return
            sup_id = sup_id_row[0]

            cur.execute("""
            UPDATE product SET category_id=?,supplier_id=?,name=?,price=?,qty=?,status=?
            WHERE pid=?
            """, (cat_id, sup_id, self.var_pname.get(), float(self.var_price.get()),
                  int(self.var_quantity.get()), self.var_status.get(), int(self.var_pid.get())))

            con.commit()
            con.close()
            update_product_csv()
            messagebox.showinfo("Success","Product updated successfully!")
            self.show()
            self.clear()
        except Exception as ex:
            messagebox.showerror("Error",f"Update failed: {str(ex)}")

    # ================= Delete =================
    def delete(self):

        if self.var_pid.get()=="":
            messagebox.showerror("Error","Select product")
            return

        con=sqlite3.connect("ics.db", timeout=10)
        cur=con.cursor()

        cur.execute("DELETE FROM product WHERE pid=?",(self.var_pid.get(),))

        con.commit()
        # Update CSV File
        update_product_csv()
        con.close()

        messagebox.showinfo("Deleted","Product Deleted Successfully")

        self.clear()
        self.show()

    # ================= Clear =================
    def clear(self):

        self.var_cat.set("Select")
        self.var_supplier.set("Select")
        self.var_pname.set("")
        self.var_price.set("")
        self.var_quantity.set("")
        self.var_status.set("Active")
        self.var_pid.set("")
        self.var_searchtxt.set("")
        self.var_searchby.set("Select")

    # ================= Search =================
    def search(self):

        field_map={
        "Category":"Category",
        "Supplier":"Supplier",
        "Name":"Name"
        }

        if self.var_searchby.get()=="Select":
            messagebox.showerror("Error","Select search option")
            return

        if self.var_searchtxt.get()=="":
            messagebox.showerror("Error","Enter search text")
            return

        column=field_map[self.var_searchby.get()]

        con=sqlite3.connect("ics.db", timeout=10)
        cur=con.cursor()

        cur.execute(f"SELECT * FROM product WHERE {column} LIKE ?",
        ('%'+self.var_searchtxt.get()+'%',))

        rows=cur.fetchall()

        self.ProductTable.delete(*self.ProductTable.get_children())

        for row in rows:
            self.ProductTable.insert('',END,values=row)

        con.close()


if __name__=="__main__":

    root=Tk()
    obj=productclass(root)
    root.mainloop()