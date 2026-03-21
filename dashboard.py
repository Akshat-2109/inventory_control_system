from tkinter import *
from PIL import Image, ImageTk
import os
import sqlite3
import time
import subprocess
import sys
from tkinter import messagebox

from employee import employeeClass
from supplier import supplierClass
from category import categoryClass
from product import productclass
from sales import SalesClass


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(BASE_DIR, "images")
DB_PATH = os.path.join(BASE_DIR, "ics.db")
BILL_DIR = os.path.join(BASE_DIR, "bill")


class INS:

    def __init__(self, root):
        self.root = root
        self.root.geometry("1350x700+0+0")
        self.root.title("Inventory Control System | By Akshat Jain")
        self.root.config(bg="white")

        # ===== TITLE =====
        img_path = os.path.join(IMG_DIR, "logo1.png")

        try:
            self.icon_title = ImageTk.PhotoImage(Image.open(img_path))
        except:
            self.icon_title = None

        title = Label(
            self.root,
            text="Inventory Control System",
            image=self.icon_title,
            compound=LEFT,
            font=("times new roman", 40, "bold"),
            bg="#010c48",
            fg="white",
            anchor="w",
            padx=20
        )
        title.place(x=0, y=0, relwidth=1, height=70)

        # ===== LOGOUT BUTTON =====
        Button(
            self.root,
            text="Logout",
            command=self.logout,
            font=("times new roman", 15, "bold"),
            bg="yellow",
            cursor="hand2"
        ).place(x=1150, y=10, height=50, width=150)

        # ===== CLOCK =====
        self.lbl_clock = Label(
            self.root,
            text="Welcome to Inventory Control System",
            font=("times new roman", 15),
            bg="#4d636d",
            fg="white"
        )
        self.lbl_clock.place(x=0, y=70, relwidth=1, height=30)

        # ===== LEFT MENU =====
        LeftMenu = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        LeftMenu.place(x=0, y=102, width=200, height=565)

        try:
            menu_img = Image.open(os.path.join(IMG_DIR, "menu_im.png"))
            menu_img = menu_img.resize((200, 200), Image.LANCZOS)
            self.MenuLogo = ImageTk.PhotoImage(menu_img)
            Label(LeftMenu, image=self.MenuLogo).pack(side=TOP, fill=X)
        except:
            pass

        try:
            self.icon_side = ImageTk.PhotoImage(
                Image.open(os.path.join(IMG_DIR, "side.png"))
            )
        except:
            self.icon_side = None

        Label(
            LeftMenu,
            text="Menu",
            font=("times new roman", 20),
            bg="#009688"
        ).pack(side=TOP, fill=X)

        # ===== MENU BUTTONS =====
        self.create_menu_button(LeftMenu, "Employee", self.employee)
        self.create_menu_button(LeftMenu, "Supplier", self.supplier)
        self.create_menu_button(LeftMenu, "Category", self.category)
        self.create_menu_button(LeftMenu, "Product", self.product)
        self.create_menu_button(LeftMenu, "Sales", self.sales)

        self.create_menu_button(LeftMenu, "Exit", self.root.destroy)

        # ===== DASHBOARD BOXES =====
        self.lbl_employee = self.create_dashboard_box("Total Employee", "#33bbf9", 300, 120)
        self.lbl_supplier = self.create_dashboard_box("Total Supplier", "#ff5722", 650, 120)
        self.lbl_category = self.create_dashboard_box("Total Category", "#4f01f7", 1000, 120)
        self.lbl_product = self.create_dashboard_box("Total Product", "#ffc107", 300, 300)
        self.lbl_sales = self.create_dashboard_box("Total Sales", "#009612", 650, 300)

        # ===== FOOTER =====
        Label(
            self.root,
            text="ICS - Inventory Control System\nFor Technical Issues Contact: 6398xxxx70",
            font=("times new roman", 12),
            bg="#4d636d",
            fg="white"
        ).pack(side=BOTTOM, fill=X)

        self.update_content()

    # ===================== MENU BUTTON =====================
    def create_menu_button(self, parent, text, command):

        Button(
            parent,
            text=text,
            command=command,
            image=self.icon_side,
            compound=LEFT,
            padx=5,
            anchor="w",
            font=("times new roman", 20, "bold"),
            bg="white",
            bd=3,
            cursor="hand2"
        ).pack(side=TOP, fill=X)

    # ===================== DASHBOARD BOX =====================
    def create_dashboard_box(self, title, color, x, y):

        lbl = Label(
            self.root,
            text=f"{title}\n[ 0 ]",
            bd=5,
            relief=RIDGE,
            bg=color,
            fg="white",
            font=("goudy old style", 20, "bold")
        )

        lbl.place(x=x, y=y, height=150, width=300)

        return lbl

    # ===================== OPEN WINDOWS =====================
    def employee(self):
        self.new_win = Toplevel(self.root)
        employeeClass(self.new_win)

    def supplier(self):
        self.new_win = Toplevel(self.root)
        supplierClass(self.new_win)

    def category(self):
        self.new_win = Toplevel(self.root)
        categoryClass(self.new_win)

    def product(self):
        self.new_win = Toplevel(self.root)
        productclass(self.new_win)

    def sales(self):
        self.new_win = Toplevel(self.root)
        SalesClass(self.new_win)

    # ===================== UPDATE DASHBOARD =====================
    def update_content(self):

        try:
            with sqlite3.connect(DB_PATH) as con:
                cur = con.cursor()

                cur.execute("SELECT COUNT(*) FROM product")
                product = cur.fetchone()[0]

                cur.execute("SELECT COUNT(*) FROM supplier")
                supplier = cur.fetchone()[0]

                cur.execute("SELECT COUNT(*) FROM category")
                category = cur.fetchone()[0]

                cur.execute("SELECT COUNT(*) FROM employee")
                employee = cur.fetchone()[0]

                sales = len([f for f in os.listdir(BILL_DIR) if f.endswith(".txt")])

                self.lbl_product.config(text=f"Total Product\n[ {product} ]")
                self.lbl_supplier.config(text=f"Total Supplier\n[ {supplier} ]")
                self.lbl_category.config(text=f"Total Category\n[ {category} ]")
                self.lbl_employee.config(text=f"Total Employee\n[ {employee} ]")
                self.lbl_sales.config(text=f"Total Sales\n[ {sales} ]")

            time_ = time.strftime("%I:%M:%S")
            date_ = time.strftime("%d-%m-%Y")

            self.lbl_clock.config(
                text=f"Welcome to Inventory Control System    Date: {date_}    Time: {time_}"
            )

            self.lbl_clock.after(1000, self.update_content)

        except Exception as ex:
            messagebox.showerror("Error", f"Error: {str(ex)}", parent=self.root)

    # ===================== LOGOUT =====================
    def logout(self):

        self.root.destroy()
        subprocess.run([sys.executable, "login.py"])


# ================= MAIN =================
if __name__ == "__main__":

    root = Tk()
    obj = INS(root)
    root.mainloop()