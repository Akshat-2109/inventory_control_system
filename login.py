from tkinter import *
import os
import sys
import sqlite3
import subprocess
import hashlib
import random
import smtplib
import email.mime.text
from PIL import Image, ImageTk
from tkinter import messagebox

# ================= PATH SETUP =================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(BASE_DIR, "images")
DB_PATH = os.path.join(BASE_DIR, "ics.db")

# ================= EMAIL CONFIG =================
# Fill in your Gmail credentials here (use an App Password, not your real password)
SMTP_EMAIL = "your_email@gmail.com"
SMTP_PASSWORD = "your_app_password"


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
               text="Forgot Password?",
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
                    (int(emp_id), password)
                )
                user = cur.fetchone()

                if user is None:
                    messagebox.showerror("Error", "Invalid Employee ID or Password", parent=self.root)
                else:
                    self.root.destroy()
                    if user[0] == "Admin":
                        subprocess.run([sys.executable, os.path.join(BASE_DIR, "dashboard.py")])
                    else:
                        subprocess.run([sys.executable, os.path.join(BASE_DIR, "billing.py")])

        except Exception as ex:
            messagebox.showerror("Error", f"Database Error: {str(ex)}", parent=self.root)

    # ============ Send OTP via Email ============
    def send_otp_email(self, recipient_email, otp):
        try:
            msg = email.mime.text.MIMEText(
                f"Hello,\n\nYour OTP for password reset is: {otp}\n\n"
                f"This OTP is valid for 5 minutes.\n\n"
                f"If you did not request this, please ignore this email.\n\n"
                f"Regards,\nInventory Control System"
            )
            msg["Subject"] = "Password Reset OTP - Inventory Control System"
            msg["From"] = SMTP_EMAIL
            msg["To"] = recipient_email

            with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
                server.login(SMTP_EMAIL, SMTP_PASSWORD)
                server.sendmail(SMTP_EMAIL, recipient_email, msg.as_string())
            return True
        except Exception as ex:
            messagebox.showerror(
                "Email Error",
                f"Could not send OTP email.\n"
                f"Please check SMTP credentials in login.py.\n\nError: {str(ex)}",
                parent=self.root
            )
            return False

    # ============ Forgot Password Window ============
    def forget_window(self):
        emp_id = self.employee_id.get().strip()

        if emp_id == "":
            messagebox.showerror("Error", "Please enter your Employee ID first", parent=self.root)
            return

        try:
            emp_id_int = int(emp_id)
        except ValueError:
            messagebox.showerror("Error", "Employee ID must be a number", parent=self.root)
            return

        try:
            with sqlite3.connect(DB_PATH) as con:
                cur = con.cursor()
                cur.execute("SELECT email FROM employee WHERE eid=?", (emp_id_int,))
                user = cur.fetchone()

                if user is None:
                    messagebox.showerror("Error", "No employee found with this ID", parent=self.root)
                    return

                email_addr = user[0]
                if not email_addr or email_addr.strip() == "":
                    messagebox.showerror(
                        "Error",
                        "No email address is registered for this Employee ID.\n"
                        "Please contact the administrator.",
                        parent=self.root
                    )
                    return

        except Exception as ex:
            messagebox.showerror("Error", f"Database Error: {str(ex)}", parent=self.root)
            return

        # Generate 6-digit OTP
        otp_generated = str(random.randint(100000, 999999))

        # Send OTP
        if not self.send_otp_email(email_addr, otp_generated):
            return

        # ====== OTP Verification Window ======
        otp_win = Toplevel(self.root)
        otp_win.title("Forgot Password - OTP Verification")
        otp_win.geometry("430x380+460+160")
        otp_win.resizable(False, False)
        otp_win.grab_set()

        # Header
        Label(otp_win,
              text="Password Reset",
              font=("goudy old style", 18, "bold"),
              bg="#3f51b5",
              fg="white").pack(fill=X)

        Label(otp_win,
              text=f"OTP sent to: {email_addr[:4]}***@{email_addr.split('@')[-1]}",
              font=("times new roman", 11),
              fg="#555555").pack(pady=(15, 2))

        Label(otp_win,
              text="Enter the 6-digit OTP sent to your email",
              font=("times new roman", 12)).pack(pady=2)

        # OTP Entry
        otp_frame = Frame(otp_win, bg="white")
        otp_frame.pack(pady=8)
        Label(otp_frame, text="OTP:", font=("times new roman", 13), bg="white").grid(row=0, column=0, padx=5)
        var_otp = StringVar()
        Entry(otp_frame, textvariable=var_otp, font=("times new roman", 14),
              bg="#ECECEC", width=12, justify="center").grid(row=0, column=1, padx=5)

        Label(otp_win, text="New Password:", font=("times new roman", 13)).pack(pady=(10, 2))
        var_newpass = StringVar()
        Entry(otp_win, textvariable=var_newpass, show="*",
              font=("times new roman", 13), bg="#ECECEC", width=22).pack()

        Label(otp_win, text="Confirm New Password:", font=("times new roman", 13)).pack(pady=(8, 2))
        var_confirmpass = StringVar()
        Entry(otp_win, textvariable=var_confirmpass, show="*",
              font=("times new roman", 13), bg="#ECECEC", width=22).pack()

        # ====== Reset Password Action ======
        def reset_password():
            entered_otp = var_otp.get().strip()
            new_pass = var_newpass.get().strip()
            confirm_pass = var_confirmpass.get().strip()

            if entered_otp == "":
                messagebox.showerror("Error", "Please enter the OTP", parent=otp_win)
                return

            if entered_otp != otp_generated:
                messagebox.showerror("Error", "Incorrect OTP. Please try again.", parent=otp_win)
                return

            if new_pass == "":
                messagebox.showerror("Error", "New password cannot be empty", parent=otp_win)
                return

            if len(new_pass) < 6:
                messagebox.showerror("Error", "Password must be at least 6 characters", parent=otp_win)
                return

            if new_pass != confirm_pass:
                messagebox.showerror("Error", "Passwords do not match", parent=otp_win)
                return

            try:
                with sqlite3.connect(DB_PATH) as con:
                    cur = con.cursor()
                    cur.execute(
                        "UPDATE employee SET password=? WHERE eid=?",
                        (new_pass, emp_id_int)
                    )
                    con.commit()

                    # Also update CSV if it exists
                    import csv
                    csv_path = os.path.join(BASE_DIR, "employee.csv")
                    if os.path.exists(csv_path):
                        cur.execute("SELECT * FROM employee")
                        rows = cur.fetchall()
                        with open(csv_path, 'w', newline='') as f:
                            writer = csv.DictWriter(f, fieldnames=[
                                'eid', 'name', 'email', 'gender', 'contact',
                                'dob', 'doj', 'password', 'utype', 'address', 'salary'
                            ])
                            writer.writeheader()
                            for r in rows:
                                writer.writerow({
                                    'eid': r[0], 'name': r[1], 'email': r[2],
                                    'gender': r[3], 'contact': r[4], 'dob': r[5],
                                    'doj': r[6], 'password': r[7], 'utype': r[8],
                                    'address': r[9], 'salary': r[10]
                                })

                messagebox.showinfo(
                    "Success",
                    "Password has been reset successfully!\nYou can now log in with your new password.",
                    parent=otp_win
                )
                otp_win.destroy()

            except Exception as ex:
                messagebox.showerror("Error", f"Failed to update password: {str(ex)}", parent=otp_win)

        Button(otp_win,
               text="Verify OTP & Reset Password",
               command=reset_password,
               font=("Arial Rounded MT Bold", 12),
               bg="#3f51b5",
               fg="white",
               cursor="hand2").pack(pady=14, ipadx=5, ipady=4)


# ================= RUN APP =================
if __name__ == "__main__":
    root = Tk()
    Login_System(root)
    root.mainloop()
