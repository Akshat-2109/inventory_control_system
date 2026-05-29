from tkinter import * 
from PIL import Image, ImageTk
import os
import subprocess
import sys
from tkinter import ttk, messagebox
import sqlite3
import time
import tempfile
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "ics.db")

class billclass:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1350x700+0+0")
        self.root.title("Inventory Control System | By Akshat Jain")
        self.root.config(bg="white")
        self.cart_list=[]
        self.chk_print=0
        # === TITLE ===
        # Get absolute path to the image inside "images" folder
        img_path = os.path.join(os.path.dirname(__file__), "images", "logo1.png")

        # Load image safely
        self.icon_title = ImageTk.PhotoImage(Image.open(img_path))

        # Create label with image + text
        title = Label( self.root, text="Inventory Control System", image=self.icon_title, compound=LEFT, font=("times new roman", 40, "bold"), bg="#010c48", fg="white", anchor="w", padx=20 )
        title.place(x=0, y=0, relwidth=1, height=70)

        # === Button ===
        btn_logout=Button( self.root, text="Logout", command=self.logout,font=("times new roman", 15, "bold"), bg="yellow", cursor="hand2" ).place(x=1150,y=10,height=50,width=150)

         # === Clock ===
        self.lbl_clock= Label( self.root, text="Welcome to Inventory Control System \t \t Date: DD-MM-YYYY\t\t Time: HH:MM:SS", font=("times new roman", 15), bg="#4d636d", fg="white", )
        self.lbl_clock.place(x=0, y=70, relwidth=1, height=30)


        #====Product Frame====
        product_frame1=Frame(self.root,bd=4,relief=RIDGE,bg="white")
        product_frame1.place(x=10,y=110,width=410,height=550)

        pTitle=Label(product_frame1,text="All Products",font=("goudy old style",20,"bold"),bg="#262626",fg="white").pack(side=TOP,fill=X)

        #===Product Search Frame====
        self.var_search=StringVar()

        product_frame2=Frame(product_frame1,bd=2,relief=RIDGE,bg="white")
        product_frame2.place(x=2,y=42,width=398,height=90)

        lbl_search=Label(product_frame2,text="Search Product | By Name",font=("times new roman",15,"bold"),bg="white").place(x=2,y=5)
        lbl_search=Label(product_frame2,text="Product Name",font=("times new roman",15,"bold"),bg="white").place(x=5,y=45)
        txt_search=Entry(product_frame2,textvariable=self.var_search,font=("times new roman",15,"bold"),bg="lightyellow").place(x=130,y=47,width=150,height=22)
        btn_search=Button(product_frame2,text="Search",command=self.search,font=("goudy old  style",15),bg="#2196f3",fg="white",cursor="hand2").place(x=285,y=45,width=100,height=25)
        btn_show_all=Button(product_frame2,text="Show All",command=self.show,font=("goudy old  style",15),bg="#083531",fg="white",cursor="hand2").place(x=285,y=10,width=100,height=25)


        #===Product Details Frame====
        product_frame3=Frame(product_frame1,bd=3,relief=RIDGE)
        product_frame3.place(x=2,y=140,width=398,height=375)

        scrolly=Scrollbar(product_frame3,orient=VERTICAL)
        scrollx=Scrollbar(product_frame3,orient=HORIZONTAL)

        self.productTable=ttk.Treeview(product_frame3,columns=("pid","name","price","qty","status"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)
        scrollx.config(command=self.productTable.xview)
        scrolly.config(command=self.productTable.yview)

        self.productTable.heading("pid",text="PID")
        self.productTable.heading("name",text="Name")
        self.productTable.heading("price",text="Price")
        self.productTable.heading("qty",text="QTY")
        self.productTable.heading("status",text="Status")
        self.productTable["show"]="headings"

        self.productTable.column("pid",width=40)
        self.productTable.column("name",width=100)
        self.productTable.column("price",width=100)
        self.productTable.column("qty",width=40)
        self.productTable.column("status",width=70)
        self.productTable.pack(fill=BOTH,expand=1)
        self.productTable.bind("<ButtonRelease-1>",self.get_data)
        lbl_note=Label(product_frame1,text="Note:'Enter 0 Quantity to remove product from the cart'",font=("goudy old style",12),anchor="w",bg="white",fg="red").pack(side=BOTTOM,fill=X)


        #====Customer Frame====
        self.var_cname=StringVar()
        self.var_contact=StringVar()
        customer_frame=Frame(self.root,bd=4,relief=RIDGE,bg="white")
        customer_frame.place(x=420,y=110,width=530,height=70)
        cTitle=Label(customer_frame,text="Customer Details",font=("goudy old style",15),bg="lightgrey").pack(side=TOP,fill=X)

        lbl_name=Label(customer_frame,text="Name",font=("times new roman",15),bg="white").place(x=5,y=35)
        txt_name=Entry(customer_frame,textvariable=self.var_cname,font=("times new roman",13),bg="lightyellow").place(x=80,y=35,width=180)

        lbl_contact=Label(customer_frame,text="Contact No.",font=("times new roman",15),bg="white").place(x=270,y=35)
        txt_contact=Entry(customer_frame,textvariable=self.var_contact,font=("times new roman",13),bg="lightyellow").place(x=380,y=35,width=140)

        #===Cal Cart Frame====
        cal_cart_frame=Frame(self.root,bd=2,relief=RIDGE,bg="white")
        cal_cart_frame.place(x=420,y=190,width=530,height=360)

        #===Calulator Frame====
        self.var_cal_input=StringVar()
        cal_frame=Frame(cal_cart_frame,bd=2,relief=RIDGE,bg="white")
        cal_frame.place(x=5,y=10,width=268,height=330)

        txt_cal_input=Entry(cal_frame,textvariable=self.var_cal_input,font=("arial",15,"bold"),width=22,bd=9,relief=GROOVE,state='readonly',justify=RIGHT)
        txt_cal_input.grid(row=0,columnspan=4)

        btn_7=Button(cal_frame,text='7',font=("arial",15,"bold"),command=lambda:self.get_input(7),bd=5,width=4,pady=10,cursor='hand2').grid(row=1,column=0)
        btn_8=Button(cal_frame,text='8',font=("arial",15,"bold"),command=lambda:self.get_input(8),bd=5,width=4,pady=10,cursor='hand2').grid(row=1,column=1)
        btn_9=Button(cal_frame,text='9',font=("arial",15,"bold"),command=lambda:self.get_input(9),bd=5,width=4,pady=10,cursor='hand2').grid(row=1,column=2)
        btn_sum=Button(cal_frame,text='+',font=("arial",15,"bold"),command=lambda:self.get_input('+'),bd=5,width=4,pady=10,cursor='hand2').grid(row=1,column=3)
        
        btn_4=Button(cal_frame,text='4',font=("arial",15,"bold"),command=lambda:self.get_input(4),bd=5,width=4,pady=10,cursor='hand2').grid(row=2,column=0)
        btn_5=Button(cal_frame,text='5',font=("arial",15,"bold"),command=lambda:self.get_input(5),bd=5,width=4,pady=10,cursor='hand2').grid(row=2,column=1)
        btn_6=Button(cal_frame,text='6',font=("arial",15,"bold"),command=lambda:self.get_input(6),bd=5,width=4,pady=10,cursor='hand2').grid(row=2,column=2)
        btn_sub=Button(cal_frame,text='-',font=("arial",15,"bold"),command=lambda:self.get_input('-'),bd=5,width=4,pady=10,cursor='hand2').grid(row=2,column=3)

        btn_1=Button(cal_frame,text='1',font=("arial",15,"bold"),command=lambda:self.get_input(1),bd=5,width=4,pady=10,cursor='hand2').grid(row=3,column=0)
        btn_2=Button(cal_frame,text='2',font=("arial",15,"bold"),command=lambda:self.get_input(2),bd=5,width=4,pady=10,cursor='hand2').grid(row=3,column=1)
        btn_3=Button(cal_frame,text='3',font=("arial",15,"bold"),command=lambda:self.get_input(3),bd=5,width=4,pady=10,cursor='hand2').grid(row=3,column=2)
        btn_mul=Button(cal_frame,text='*',font=("arial",15,"bold"),command=lambda:self.get_input('*'),bd=5,width=4,pady=10,cursor='hand2').grid(row=3,column=3)

        btn_0=Button(cal_frame,text='0',font=("arial",15,"bold"),command=lambda:self.get_input(0),bd=5,width=4,pady=15,cursor='hand2').grid(row=4,column=0)
        btn_c=Button(cal_frame,text='c',font=("arial",15,"bold"),command=self.clear_cal,bd=5,width=4,pady=15,cursor='hand2').grid(row=4,column=1)
        btn_eq=Button(cal_frame,text='=',font=("arial",15,"bold"),command=self.perform_cal,bd=5,width=4,pady=15,cursor='hand2').grid(row=4,column=2)
        btn_div=Button(cal_frame,text='/',font=("arial",15,"bold"),command=lambda:self.get_input('/'),bd=5,width=4,pady=15,cursor='hand2').grid(row=4,column=3)


        #===Cart Frame====
        cart_frame=Frame(cal_cart_frame,bd=3,relief=RIDGE)
        cart_frame.place(x=280,y=8,width=245,height=342)
        self.cartTitle=Label(cart_frame,text="Cart   Total Product: [0]",font=("goudy old style",15),bg="lightgrey")
        self.cartTitle.pack(side=TOP,fill=X)


        scrolly=Scrollbar(cart_frame,orient=VERTICAL)
        scrollx=Scrollbar(cart_frame,orient=HORIZONTAL)

        self.cartTable=ttk.Treeview(cart_frame,columns=("pid","name","price","qty"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)
        scrollx.config(command=self.cartTable.xview)
        scrolly.config(command=self.cartTable.yview)

        self.cartTable.heading("pid",text="PID")
        self.cartTable.heading("name",text="Name")
        self.cartTable.heading("price",text="Price")
        self.cartTable.heading("qty",text="QTY")
        self.cartTable["show"]="headings"

        self.cartTable.column("pid",width=40)
        self.cartTable.column("name",width=90)
        self.cartTable.column("price",width=90)
        self.cartTable.column("qty",width=40)
        self.cartTable.pack(fill=BOTH,expand=1)
        self.cartTable.bind("<ButtonRelease-1>",self.get_data_cart)

        #===Add cart widgets Frame====
        self.var_pid=StringVar()
        self.var_pname=StringVar()
        self.var_price=StringVar()
        self.var_qty=StringVar()
        self.var_stock=StringVar()
        add_cartWidgetFrame=Frame(self.root,bd=2,relief=RIDGE,bg="white")
        add_cartWidgetFrame.place(x=420,y=550,width=530,height=110)

        lbl_p_name=Label(add_cartWidgetFrame,text="Product Name",font=("times new roman",15),bg="white").place(x=5,y=5)
        txt_p_name=Entry(add_cartWidgetFrame,textvariable=self.var_pname,font=("times new roman",15),bg="lightyellow",state='readonly').place(x=5,y=35,width=190,height=22)

        lbl_p_price=Label(add_cartWidgetFrame,text="Price Per Quantity",font=("times new roman",15),bg="white").place(x=230,y=5)
        txt_p_price=Entry(add_cartWidgetFrame,textvariable=self.var_price,font=("times new roman",15),bg="lightyellow",state='readonly').place(x=230,y=35,width=150,height=22)

        lbl_p_qty=Label(add_cartWidgetFrame,text="Quantity",font=("times new roman",15),bg="white").place(x=390,y=5)
        txt_p_qty=Entry(add_cartWidgetFrame,textvariable=self.var_qty,font=("times new roman",15),bg="lightyellow").place(x=390,y=35,width=120,height=22)

        self.lbl_instock=Label(add_cartWidgetFrame,text="In Stock",font=("times new roman",15),bg="white")
        self.lbl_instock.place(x=5,y=70)
        
        btn_clear_cart=Button(add_cartWidgetFrame,text="Clear",command=self.clear_cart,font=("times new roman",15,"bold"),bg="lightgray",cursor="hand2").place(x=180,y=70,width=150,height=30)
        btn_add_cart=Button(add_cartWidgetFrame,text="ADD|Update Cart",command=self.add_update_cart,font=("times new roman",15,"bold"),bg="lightGreen",cursor="hand2").place(x=340,y=70,width=180,height=30)

        #============Billing area frame=================
        billFrame=Frame(self.root,bd=2,relief=RIDGE,bg='white')
        billFrame.place(x=953,y=110,width=390,height=400)

        bTitle=Label(billFrame,text="Customer Bill Area",font=("goudy old style",20,"bold"),bg="#252525",fg="white").pack(side=TOP,fill=X)
        scrolly=Scrollbar(billFrame,orient=VERTICAL)
        scrolly.pack(side=RIGHT,fill=Y)

        self.txt_bill_area=Text(billFrame,yscrollcommand=scrolly.set)
        self.txt_bill_area.pack(fill=BOTH,expand=1)
        scrolly.config(command=self.txt_bill_area.yview)

        #==================Billing buttons===============
        billMenuFrame=Frame(self.root,bd=2,relief=RIDGE,bg='white')
        billMenuFrame.place(x=953,y=520,width=390,height=140)

        self.lbl_amnt=Label(billMenuFrame,text='Bill Amount\n[0]',font=("goudy old style",15,"bold"),bg="#3f51b5",fg="white")
        self.lbl_amnt.place(x=2,y=5,width=120,height=65)

        self.lbl_discount=Label(billMenuFrame,text='Discount\n[5%]',font=("goudy old style",15,"bold"),bg="#8bc34a",fg="white")
        self.lbl_discount.place(x=124,y=5,width=120,height=65)

        self.lbl_net_pay=Label(billMenuFrame,text='Net Pay\n[0]',font=("goudy old style",15,"bold"),bg="#607d8b",fg="white")
        self.lbl_net_pay.place(x=246,y=5,width=130,height=65)

        btn_lbl_print=Button(billMenuFrame,text='Print',cursor="hand2",command=self.print_bil,font=("goudy old style",15,"bold"),bg="green",fg="white")
        btn_lbl_print.place(x=2,y=75,width=120,height=60)

        btn_clear_all=Button(billMenuFrame,text='Clear All',command=self.clear_all,cursor="hand2",font=("goudy old style",15,"bold"),bg="blue",fg="white")
        btn_clear_all.place(x=124,y=75,width=120,height=60)

        btn_generate=Button(billMenuFrame,text='Generate Bill',command=self.generate_bill,cursor="hand2",font=("goudy old style",15,"bold"),bg="purple",fg="white")
        btn_generate.place(x=246,y=75,width=130,height=60)

        #====footer====
        footer=Label(self.root,text="ICS-Inventory Control System | Developed By Akshat Jain",font=("times new roman",11),bg="#4d636d",fg="white").pack(side=BOTTOM,fill=X)

        self.show()
        self.update_date_time()
        # self.bill_top()
# ======================All Function=============================
    def get_input(self,num):
        xnum=self.var_cal_input.get()+str(num)
        self.var_cal_input.set(xnum)

    def clear_cal(self):
        self.var_cal_input.set('')

    def perform_cal(self):
        result=self.var_cal_input.get()
        self.var_cal_input.set(eval(result))


    def show(self):
        con=sqlite3.connect(database=r'ics.db', timeout=10)
        cur=con.cursor()
        try:
            cur.execute("select pid,name,price,qty from product where status='Active'")
            rows=cur.fetchall()
            self.productTable.delete(*self.productTable.get_children())
            for row in rows:
                self.productTable.insert('',END,values=row)
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to :{str(ex)}",parent=self.root)
        finally:
            con.close()

    def search(self):
        con=sqlite3.connect(database=r'ics.db', timeout=10)
        cur=con.cursor()
        try:
            if self.var_search.get()=="":
                messagebox.showerror("Error","Search input should be required",parent=self.root)
            else:
                query = """
                SELECT pid, name, price, qty, status 
                FROM product 
                WHERE name LIKE ? AND status = 'Active'
                """
                cur.execute(query, ('%' + self.var_search.get() + '%',))
                rows = cur.fetchall()
                if len(rows)!=0:
                    self.productTable.delete(*self.productTable.get_children())
                    for row in rows:
                        self.productTable.insert('',END,values=row)
                else:
                    messagebox.showerror("Error","No record found!!!",parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to :{str(ex)}",parent=self.root)
        finally:
            con.close()

    def get_data(self,ev):
        f=self.productTable.focus()
        content=(self.productTable.item(f))
        row=content['values']
        self.var_pid.set(row[0])
        self.var_pname.set(row[1])
        self.var_price.set(row[2])
        self.var_qty.set('1')
        self.lbl_instock.config(text=f"In Stock [{str(row[3])}]")
        self.var_stock.set(row[3])
        

    def get_data_cart(self,ev):
        f=self.cartTable.focus()
        content=(self.cartTable.item(f))
        row=content['values']
        self.var_pid.set(row[0])
        self.var_pname.set(row[1])
        self.var_price.set(row[2])
        # self.lbl_instock.config(text=f"In Stock [{str(row[3])}]")
        self.var_stock.set(row[3])
        self.var_qty.set(row[3])

    def add_update_cart(self):
        if self.var_pid.get()=='':
            messagebox.showerror('Error',"Please select product from the list",parent=self.root)
        # elif self.var_qty.get()=='':
        #     messagebox.showerror('Error',"Quantity is Required",parent=self.root)
        elif (not self.var_qty.get().isdigit()) or (not self.var_stock.get().isdigit()):
            messagebox.showerror('Error', "Quantity and Stock must be numeric", parent=self.root)
        elif int(self.var_qty.get()) > int(self.var_stock.get()):
            messagebox.showerror('Error', "Invalid Quantity (Exceeds Stock)", parent=self.root)
        else:
            # price_cal=int(self.var_qty.get())*float(self.var_price.get())
            # price_cal=float(price_cal)
            price_cal=self.var_price.get()
            cart_data=[self.var_pid.get(),self.var_pname.get(),price_cal,self.var_qty.get(),self.var_stock.get()]
            #=====Update Cart=====
            present='no'
            index_=0
            for row in self.cart_list:
                if self.var_pid.get()==row[0]:
                    present='yes'
                    break
                index_+=1
            if present=='yes':
                op=messagebox.askyesno('Confirm',"Product already present\nDo you want to Update| Remove from the Cart",parent=self.root)
                if op==True:
                    if self.var_qty.get()=="0":
                        self.cart_list.pop(index_)
                    else:
                        # self.cart_list[index_][2]=price_cal
                        self.cart_list[index_][3]=self.var_qty.get()
            else:
                self.cart_list.append(cart_data)
            self.show_cart()
            self.bill_updates()

    def bill_updates(self):
        self.bill_amnt=0
        self.net_pay=0
        self.discount=0
        for row in self.cart_list:
            self.bill_amnt=self.bill_amnt+(float(row[2])*int(row[3]))
        
        self.discount=(self.bill_amnt*5)/100
        self.net_pay=self.bill_amnt-self.discount       #Discounted Price
        self.lbl_amnt.config(text=f'Bill Amount\n{self.bill_amnt:.2f}')
        self.lbl_net_pay.config(text=f'Net Pay\n{self.net_pay:.2f}')
        self.cartTitle.config(text=f"Cart   Total Product: [{str(len(self.cart_list))}]")




    def show_cart(self):
        try:
            self.cartTable.delete(*self.cartTable.get_children())
            for row in self.cart_list:
                self.cartTable.insert('',END,values=row)
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to :{str(ex)}",parent=self.root)
        # finally:
        #     con.close()

    def generate_bill(self):
        contact_val = self.var_contact.get().strip()
        if self.var_cname.get().strip()=='' or contact_val=='':
            messagebox.showerror('Error',"Customer Name and Contact No. are required",parent=self.root)
        elif not contact_val.isdigit() or len(contact_val)!=10:
            messagebox.showerror('Error',"Contact No. must be exactly 10 digits",parent=self.root)
        elif len(self.cart_list)==0:
            messagebox.showerror('Error',f"Please Add product to the Cart!!!",parent=self.root)
        else:
            #======Bill Top======
            self.bill_top()
            #======Bill Middle======
            self.bill_middle()
            #======Bill Bottom======
            self.bill_bottom()


            fp=open(f'bill/{str(self.invoice)}.txt','w')
            fp.write(self.txt_bill_area.get('1.0',END))
            fp.close()
            messagebox.showinfo('Saved','Bill has Been generated/Save in Backend',parent=self.root)
            self.chk_print=1

    def bill_top(self):
    # Generate unique invoice number
        self.invoice=int(time.strftime("%H%M%S"))+int(time.strftime("%d%m%Y"))

        # Bill header content
        bill_top_temp = f'''
\t\tXYZ-Inventory
\tPhone No. 98725*****, Delhi-125001
{str("="*42)}
Customer Name: {self.var_cname.get()}
Ph No.: {self.var_contact.get()}
Bill No.: {str(self.invoice)}\t\tDate: {str(time.strftime("%d/%m/%Y"))}
{str("="*42)}
Product Name\t\tQTY\tPrice
{str("="*42)}
        '''
        self.txt_bill_area.delete('1.0',END)
        self.txt_bill_area.insert('1.0',bill_top_temp)

    def bill_bottom(self):
        bill_bottom_temp=f'''
{str("="*42)}
 Bill Amount\t\tRs.{self.bill_amnt}
 Discount\t\tRs.{self.discount}
 Net Pay\t\tRs.{self.net_pay}
{str("="*42)}\n
        '''
        self.txt_bill_area.insert(END,bill_bottom_temp)

    def bill_middle(self):
        con=sqlite3.connect(database=r'ics.db', timeout=10)
        cur=con.cursor()
        try:
            for row in self.cart_list:
            # pid,name,price,qty,stock
                pid=row[0]
                name=row[1]
                qty=int(row[4])-int(row[3])
                if int(row[3])==int(row[4]):
                    status='Inactive'
                elif int(row[3])!=int(row[4]):
                    status='Active'
                price=float(row[2])*int(row[3])
                price=str(price)
                self.txt_bill_area.insert(END,"\n "+name+"\t\t"+row[3]+"\tRs."+price)
                #======Update Qty inn Product Table
                cur.execute('Update Product set qty=?,status=? where pid=?',(qty,status,pid))
                con.commit()
            self.show()
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to :{str(ex)}",parent=self.root)
        finally:
            con.close()


    def clear_cart(self):
        self.var_pid.set('')
        self.var_pname.set('')
        self.var_price.set('')
        self.var_qty.set('')
        self.lbl_instock.config(text=f"In Stock")
        self.var_stock.set('')

    def clear_all(self):
        del self.cart_list[:]
        self.var_cname.set('')
        self.var_contact.set('')
        self.txt_bill_area.delete('1.0',END)
        self.cartTitle.config(text=f"Cart   Total Product: [0]")
        self.var_search.set('')
        self.clear_cart()
        self.show()
        self.show_cart()
        self.chk_print=0
        self.lbl_amnt.config(text='Bill Amount\n[0]')
        self.lbl_net_pay.config(text='Net Pay\n[0]')
        self.bill_amnt=0
        self.net_pay=0
        self.discount=0


    def update_date_time(self):
        time_=time.strftime("%I:%M:%S")
        date_=time.strftime("%d-%m-%Y")
        self.lbl_clock.config(text=f"Welcome to Inventory Control System \t \t Date:{str(date_)}\t\t Time:{str(time_)}")
        self.lbl_clock.after(200,self.update_date_time)


    def print_bil(self):
        if self.chk_print==1:
            messagebox.showinfo('Print',"Please wait while printing",parent=self.root)
            new_file=tempfile.mktemp('.txt')
            open(new_file,'w').write(self.txt_bill_area.get('1.0',END))
            os.startfile(new_file,'print')
        else:
            messagebox.showinfo('Print',"Please Generate bill, to print the receipt", parent=self.root)
            
    def logout(self):
        self.root.destroy()
        subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "login.py")])

# ==== MAIN PROGRAM ====
if __name__=="__main__":
    root = Tk()
    obj = billclass(root)
    root.mainloop()

