from tkinter import *
import os
import sqlite3
import subprocess
import hashlib
from PIL import Image, ImageTk
from tkinter import messagebox

# ================= PATH SETUP =================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(BASE_DIR, "images")
DB_PATH = os.path.join(BASE_DIR, "ics.db")


class Login_System:
    def __init__(self, root):
        self.root = root
        self.root.title("Login System | Developed By Akshat Jain")
        self.root.geometry("1350x700+0+0")
        self.root.config(bg="#fafafa")

        # ============ Variables ============
        self.employee_id = StringVar()
        self.password = StringVar()

        # ============ Phone Image ============
        try:
            phone_img = Image.open(os.path.join(IMG_DIR, "phone.png"))
            self.phone_image = ImageTk.PhotoImage(phone_img)
            Label(self.root, image=self.phone_image, bg="#fafafa").place(x=200, y=50)
        except:
            pass

        # ============ Login Frame ============
        login_frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        login_frame.place(x=650, y=90, width=350, height=460)

        Label(login_frame, text="Login System",
              font=("Elephant", 30, "bold"),
              bg="white").place(x=0, y=30, relwidth=1)

        Label(login_frame, text="Employee ID",
              font=("Andalus", 15),
              bg="white", fg="#767171").place(x=50, y=100)

        Entry(login_frame,
              textvariable=self.employee_id,
              font=("times new roman", 15),
              bg="#ECECEC").place(x=50, y=140, width=250)

        Label(login_frame, text="Password",
              font=("Andalus", 15),
              bg="white", fg="#767171").place(x=50, y=200)

        Entry(login_frame,
              textvariable=self.password,
              show="*",
              font=("times new roman", 15),
              bg="#ECECEC").place(x=50, y=240, width=250)

        Button(login_frame,
               text="Log In",
               command=self.login,
               font=("Arial Rounded MT Bold", 15),
               bg="#00B0F0",
               fg="white",
               cursor="hand2").place(x=50, y=300, width=250, height=35)

        Label(login_frame, bg="lightgray").place(x=50, y=370, width=250, height=2)

        Label(login_frame, text="OR",
              bg="white",
              fg="lightgray",
              font=("times new roman", 15, "bold")).place(x=150, y=355)

        Button(login_frame,
               text="Forget Password?",
               command=self.forget_window,
               font=("times new roman", 13),
               bg="white",
               fg="#00759E",
               bd=0,
               cursor="hand2").place(x=100, y=390)

        # ============ Animation Images ============
        try:
            self.im1 = ImageTk.PhotoImage(Image.open(os.path.join(IMG_DIR, "im1.png")))
            self.im2 = ImageTk.PhotoImage(Image.open(os.path.join(IMG_DIR, "im2.png")))
            self.im3 = ImageTk.PhotoImage(Image.open(os.path.join(IMG_DIR, "im3.png")))

            self.lbl_change_image = Label(self.root, bg="white")
            self.lbl_change_image.place(x=367, y=153, width=242, height=428)

            self.animate()
        except:
            pass

    # ============ Image Animation ============
    def animate(self):
        self.im1, self.im2, self.im3 = self.im2, self.im3, self.im1
        self.lbl_change_image.config(image=self.im1)
        self.lbl_change_image.after(2000, self.animate)

    # ============ Password Hash ============
    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    # ============ Login Function ============
    def login(self):
        emp_id = self.employee_id.get().strip()
        password = self.password.get().strip()

        if emp_id == "" or password == "":
            messagebox.showerror("Error", "All fields are required", parent=self.root)
            return

        try:
            with sqlite3.connect(DB_PATH) as con:
                cur = con.cursor()
                cur.execute(
                    "SELECT utype FROM employee WHERE eid=? AND password=?",
                    (int(emp_id), password)   # <-- convert eid to int
                )
                user = cur.fetchone()

                if user is None:
                    messagebox.showerror("Error", "Invalid Employee ID or Password", parent=self.root)
                else:
                    self.root.destroy()
                    if user[0] == "Admin":
                        subprocess.run(["python", "dashboard.py"])
                    else:
                        subprocess.run(["python", "billing.py"])

        except Exception as ex:
            messagebox.showerror("Error", f"Database Error: {str(ex)}", parent=self.root)

    # ============ Forget Password ============
    def forget_window(self):

        emp_id = self.employee_id.get().strip()

        if emp_id == "":
            messagebox.showerror("Error", "Employee ID is required", parent=self.root)
            return

        try:
            with sqlite3.connect(DB_PATH) as con:
                cur = con.cursor()

                cur.execute("SELECT email FROM employee WHERE eid=?", (emp_id,))
                user = cur.fetchone()

                if user is None:
                    messagebox.showerror("Error", "Invalid Employee ID", parent=self.root)
                    return

                self.forget_win = Toplevel(self.root)
                self.forget_win.title("Reset Password")
                self.forget_win.geometry("400x250+500+150")

                Label(self.forget_win,
                      text="Reset Password",
                      font=("goudy old style", 18, "bold"),
                      bg="#3f51b5",
                      fg="white").pack(fill=X)

                Label(self.forget_win,
                      text="Feature coming soon 😊",
                      font=("times new roman", 14)).pack(pady=50)

        except Exception as ex:
            messagebox.showerror("Error", str(ex), parent=self.root)


# ================= RUN APP =================
if __name__ == "__main__":
    root = Tk()
    Login_System(root)
    root.mainloop()