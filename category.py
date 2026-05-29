from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import sqlite3
import os
import csv

# ===== Paths =====
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "ics.db")
CSV_FILE = os.path.join(BASE_DIR, 'category.csv')

# ===== CSV ↔ DB sync functions =====
def load_category_csv():
    """Load CSV into DB (refresh DB)"""
    if not os.path.exists(CSV_FILE):
        return
    conn = sqlite3.connect(DB_PATH, timeout=10)
    cur = conn.cursor()
    # Create table if not exists
    cur.execute("""CREATE TABLE IF NOT EXISTS category(
                    cid INTEGER PRIMARY KEY,
                    name TEXT UNIQUE
                )""")
    # Clear table first
    cur.execute("DELETE FROM category")
    with open(CSV_FILE,'r',newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            cur.execute("INSERT INTO category (cid,name) VALUES (?,?)",
                        (int(row['cid']), row['name']))
    conn.commit()
    conn.close()

def update_category_csv():
    """Update CSV from DB"""
    conn = sqlite3.connect(DB_PATH, timeout=10)
    cur = conn.cursor()
    cur.execute("SELECT * FROM category")
    rows = cur.fetchall()
    conn.close()
    with open(CSV_FILE,'w',newline='') as f:
        writer = csv.DictWriter(f,fieldnames=['cid','name'])
        writer.writeheader()
        for r in rows:
            writer.writerow({'cid':r[0],'name':r[1]})


# ===== Category GUI =====
class categoryClass:

    def __init__(self, root):

        self.root = root
        self.root.geometry("1100x500+220+130")
        self.root.title("Inventory Control System | Category")
        self.root.config(bg="white")
        self.root.focus_force()

        # ===== Variables =====
        self.var_cat_id = StringVar()
        self.var_name = StringVar()

        # ===== Title =====
        Label(
            self.root,
            text="Manage Product Category",
            font=("goudy old style",30),
            bg="#182d45",
            fg="white",
            bd=3,
            relief=RIDGE
        ).pack(side=TOP,fill=X,padx=10,pady=20)

        # ===== Category Name Entry =====
        Label(self.root,text="Enter Category Name",
              font=("goudy old style",30),bg="white").place(x=200,y=100)
        Entry(self.root,textvariable=self.var_name,
              font=("goudy old style",18),bg="lightyellow").place(x=50,y=170,width=300)

        # ===== Buttons =====
        Button(self.root,text="ADD",command=self.add,
               font=("goudy old style",15),bg="#4caf50",fg="white").place(x=360,y=170,width=100,height=30)
        Button(self.root,text="DELETE",command=self.delete,
               font=("goudy old style",15),bg="red",fg="white").place(x=470,y=170,width=100,height=30)
        Button(self.root,text="REFRESH",command=self.refresh_csv,
               font=("goudy old style",12),bg="#FFA500",fg="white").place(x=580,y=170,width=100,height=30)


        # ===== Table =====
        cat_frame = Frame(self.root,bd=3,relief=RIDGE)
        cat_frame.place(x=700,y=100,width=380,height=100)

        scrolly = Scrollbar(cat_frame,orient=VERTICAL)

        self.CategoryTable = ttk.Treeview(
            cat_frame,
            columns=("cid","name"),
            yscrollcommand=scrolly.set
        )

        scrolly.pack(side=RIGHT,fill=Y)
        scrolly.config(command=self.CategoryTable.yview)

        self.CategoryTable.heading("cid",text="Category ID")
        self.CategoryTable.heading("name",text="Name")

        self.CategoryTable["show"]="headings"

        self.CategoryTable.column("cid",width=100)
        self.CategoryTable.column("name",width=200)

        self.CategoryTable.pack(fill=BOTH,expand=1)

        self.CategoryTable.bind("<ButtonRelease-1>",self.get_data)

        # ===== Load CSV → DB → GUI =====
        load_category_csv()
        self.show()


        # ===== Images =====
        base_path = os.path.dirname(__file__)

        img1 = Image.open(os.path.join(base_path,"images","category.jpg"))
        img1 = img1.resize((500,250),Image.Resampling.LANCZOS)
        self.im1 = ImageTk.PhotoImage(img1)

        Label(self.root,image=self.im1,bd=2,relief=RAISED).place(x=50,y=220)

        img2 = Image.open(os.path.join(base_path,"images","cat.jpg"))
        img2 = img2.resize((500,250),Image.Resampling.LANCZOS)
        self.im2 = ImageTk.PhotoImage(img2)

        Label(self.root,image=self.im2,bd=2,relief=RAISED).place(x=580,y=220)

        self.show()

    # ===== Validation =====
    def validate(self):
        name = self.var_name.get().strip()
        if name=="":
            messagebox.showerror("Error","Category name required")
            return False
        if name.isdigit():
            messagebox.showerror("Error","Category name must be text")
            return False
        return True


    # ===== Add Category =====
    def add(self):
        if not self.validate():
            return

        con = sqlite3.connect(DB_PATH, timeout=10)
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM category WHERE name=?",(self.var_name.get(),))
            if cur.fetchone():
                messagebox.showerror("Error","Category already exists")
            else:
                # Assign new CID
                cur.execute("SELECT MAX(cid) FROM category")
                max_cid = cur.fetchone()[0]
                new_cid = 1 if max_cid is None else max_cid+1
                self.var_cat_id.set(str(new_cid))

                # Insert in DB
                cur.execute("INSERT INTO category (cid,name) VALUES (?,?)",(new_cid,self.var_name.get()))
                con.commit()

                # Update CSV
                update_category_csv()

                messagebox.showinfo("Success","Category added successfully")
                self.show()
                self.clear()
        except Exception as ex:
            messagebox.showerror("Error",f"Error: {str(ex)}")
        finally:
            con.close()

    # ===== Show Categories =====
    def show(self):
        con = sqlite3.connect(DB_PATH, timeout=10)
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM category")
            rows = cur.fetchall()
            self.CategoryTable.delete(*self.CategoryTable.get_children())
            for row in rows:
                self.CategoryTable.insert('',END,values=row)
        except Exception as ex:
            messagebox.showerror("Error",f"Error: {str(ex)}")
        finally:
            con.close()

    # ===== Get Table Data =====
    def get_data(self,ev):
        selected = self.CategoryTable.focus()
        if not selected: return
        row = self.CategoryTable.item(selected)["values"]
        if not row: return
        self.var_cat_id.set(row[0])
        self.var_name.set(row[1])

    # ===== Delete Category =====
    def delete(self):
        if self.var_cat_id.get()=="":
            messagebox.showerror("Error","Select category from table")
            return
        op = messagebox.askyesno("Confirm","Do you really want to delete?")
        if op:
            con = sqlite3.connect(DB_PATH, timeout=10)
            cur = con.cursor()
            try:
                cur.execute("DELETE FROM category WHERE cid=?",(self.var_cat_id.get(),))
                con.commit()

                # Update CSV after delete
                update_category_csv()

                messagebox.showinfo("Deleted","Category deleted successfully")
                self.show()
                self.clear()
            except Exception as ex:
                messagebox.showerror("Error",f"Error: {str(ex)}")
            finally:
                con.close()

    # ===== Clear Fields =====
    def clear(self):
        self.var_cat_id.set("")
        self.var_name.set("")

    # ===== Refresh CSV =====
    def refresh_csv(self):
        load_category_csv()
        self.show()
        messagebox.showinfo("Refreshed","Category table updated from CSV!")


# ===== Run Program =====
if __name__=="__main__":
    root = Tk()
    obj = categoryClass(root)
    root.mainloop()