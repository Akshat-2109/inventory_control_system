from tkinter import *
from PIL import Image, ImageTk
import os
from tkinter import messagebox


class SalesClass:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1100x500+220+130")
        self.root.title("Inventory Control System | By Akshat Jain")
        self.root.config(bg="white")
        self.root.focus_force()

        self.bill_list = []
        self.var_invoice = StringVar()

        # ========= TITLE =========
        lbl_title = Label(
            self.root,
            text="View Customer Bill",
            font=("goudy old style", 30),
            bg="#182d45",
            fg="white",
            bd=3,
            relief=RIDGE,
        )
        lbl_title.pack(side=TOP, fill=X, padx=10, pady=20)

        # ========= SEARCH AREA =========
        Label(
            self.root,
            text="Invoice No.",
            font=("times new roman", 15),
            bg="white",
        ).place(x=50, y=100)

        Entry(
            self.root,
            textvariable=self.var_invoice,
            font=("times new roman", 15),
            bg="lightyellow",
        ).place(x=160, y=100, width=180, height=28)

        Button(
            self.root,
            text="Search",
            command=self.search,
            font=("times new roman", 15),
            bg="#2196f3",
            fg="white",
            cursor="hand2",
        ).place(x=360, y=100, width=120, height=28)

        Button(
            self.root,
            text="Clear",
            command=self.clear,
            font=("times new roman", 15),
            bg="lightgrey",
            cursor="hand2",
        ).place(x=500, y=100, width=120, height=28)

        # ========= BILL LIST =========
        sales_frame = Frame(self.root, bd=3, relief=RIDGE)
        sales_frame.place(x=50, y=140, width=200, height=330)

        scrolly = Scrollbar(sales_frame, orient=VERTICAL)

        self.sales_list = Listbox(
            sales_frame,
            font=("goudy old style", 15),
            bg="white",
            yscrollcommand=scrolly.set,
        )

        scrolly.pack(side=RIGHT, fill=Y)
        scrolly.config(command=self.sales_list.yview)

        self.sales_list.pack(fill=BOTH, expand=1)

        self.sales_list.bind("<ButtonRelease-1>", self.get_data)

        # ========= BILL AREA =========
        bill_frame = Frame(self.root, bd=3, relief=RIDGE)
        bill_frame.place(x=280, y=140, width=410, height=330)

        Label(
            bill_frame,
            text="Customer Bill Area",
            font=("goudy old style", 20),
            bg="yellow",
        ).pack(side=TOP, fill=X)

        scrolly2 = Scrollbar(bill_frame, orient=VERTICAL)

        self.bill_area = Text(
            bill_frame,
            bg="lightyellow",
            yscrollcommand=scrolly2.set,
        )

        scrolly2.pack(side=RIGHT, fill=Y)
        scrolly2.config(command=self.bill_area.yview)

        self.bill_area.pack(fill=BOTH, expand=1)

        # ========= IMAGE =========
        img_path = os.path.join(os.path.dirname(__file__), "images", "cat2.jpg")

        img = Image.open(img_path)
        img = img.resize((400, 300), Image.LANCZOS)
        self.bill_pic = ImageTk.PhotoImage(img)

        Label(self.root, image=self.bill_pic).place(x=700, y=110)

        self.show()

    # ==============================
    def show(self):

        self.bill_list.clear()
        self.sales_list.delete(0, END)

        folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bill")

        # create folder if not exists
        if not os.path.exists(folder):
            os.makedirs(folder)

        for file in os.listdir(folder):
            if file.endswith(".txt"):
                self.sales_list.insert(END, file)
                self.bill_list.append(file.split(".")[0])

    # ==============================
    def get_data(self, event=None):

        try:
            if not self.sales_list.curselection():
                return

            index = self.sales_list.curselection()[0]
            file_name = self.sales_list.get(index)

            folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bill")
            file_path = os.path.join(folder, file_name)

            self.bill_area.delete("1.0", END)

            with open(file_path, "r") as file:
                self.bill_area.insert(END, file.read())

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)

    # ==============================
    def search(self):

        invoice_no = self.var_invoice.get().strip()

        if invoice_no == "":
            messagebox.showerror("Error", "Invoice number is required", parent=self.root)
            return

        folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bill")
        file_path = os.path.join(folder, f"{invoice_no}.txt")

        if os.path.exists(file_path):

            self.bill_area.delete("1.0", END)

            with open(file_path, "r") as file:
                self.bill_area.insert(END, file.read())

        else:
            messagebox.showerror(
                "Error",
                f"No record found for invoice: {invoice_no}",
                parent=self.root,
            )

    # ==============================
    def clear(self):

        self.var_invoice.set("")
        self.bill_area.delete("1.0", END)
        self.show()


# ==============================
if __name__ == "__main__":
    root = Tk()
    obj = SalesClass(root)
    root.mainloop()