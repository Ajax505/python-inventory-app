
import subprocess
from tkinter import *
from tkinter import ttk 
from PIL import Image, ImageTk
import tkinter.messagebox as msg
import connection
import sqlite3
connection.con
connection.cur

root = Tk()
root.geometry("400x700+400+0")
root.title("Admin Dashboard")
root.configure(bg="white")
root.resizable(False, False)

def update():
    productId=e1.get()
    productprice=e2.get()
    if productId and productprice:
        connection.con = sqlite3.connect('store.db')
        connection.cur = connection.con.cursor()
        connection.cur.execute('''  
        update sales set productprice=? where id=?
        ''',(productprice,productId))
        connection.con.commit()
        connection.con.close()

        if connection.cur.rowcount>0:
            msg.showinfo("success","Record updated successfully")
        else:
            msg.showerror("Prompt","Product Id is not defined")
    else:
        msg.showinfo("Prompt","please enter the product ID")


def search():
    productId = e1.get()
    if productId:
        # Ensure the connection is established
        connection.con = sqlite3.connect('store.db')  # Replace with your actual database
        connection.cur = connection.con.cursor()  # Create a cursor from the connection
        connection.cur.execute('''
        SELECT id, productname, productprice, productdecription, productsize, productcolor 
        FROM sales 
        WHERE id = ?
        ''', (productId,))
        result = connection.cur.fetchone()
        connection.con.close()  # Close the connection after the operation
        if result:
            e2.delete(0,END)
            e2.insert(0,result[2])
        #   e2.insert(0, result[2])  # Assuming result[2] is the product price
        else:
            msg.showinfo("Not Found", "Record not available")
    else:
        msg.showerror("Alert", "Please enter the product id")

def go_back():
    root.destroy()
    subprocess.Popen(["python", "explore.py"])
    print("Going back to the previous page...")
def buy():
    productprice=price.get()
    productname=title2.get()
    productdecription=desccription.get(1.0,"end")
    productsize=size_combobox.get()
    productcolor=color_combobox.get()

    if productsize=="" and productcolor=="":
        msg.showinfo("prompt","Please product size and color is compulsory")
    else:
        connection.con
        connection.cur
        connection.cur.execute('''
        insert into sales(productname,productprice,productdecription,productsize,productcolor)
        values(?,?,?,?,?) ''',(productname,productprice,productdecription,productsize,productcolor))
        connection.con.commit()
        connection.con.close()
        msg.showinfo("prompt","record submitted successfully")


# The HEADER 
header = Frame(root, bg="#0d4f5c", height=250, width=400)
header.place(x=0, y=0)

title = Label(header, text="Admin Page", bg="#0d4f5c", fg="white", font=("Arial",16,"bold"))
title.place(x=20, y=20)

img = Image.open("images/admin.png")
img = img.resize((130,130))
photo = ImageTk.PhotoImage(img)

image_label = Label(header, image=photo, bg="#0d4f5c")
image_label.place(x=140, y=80)

lbl1=Label(root, text="Sales Records", font=("Arial",30,"bold"), bg="#0d4f5c",fg="white").place(x=80,y=200)
# Treeview widget
columns = ("ID", "Name", "Price", "Description","Size","Color")
tree = ttk.Treeview(root, columns=columns, show="headings",height=5)
# tree.place(x=20,y=280)

# Define headings
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=60, anchor="ne")

# Fetch and insert records
connection.cur.execute("SELECT * FROM sales")
rows = connection.cur.fetchall()
for row in rows:
    tree.insert("", END, values=row)

# Scrollbar
scrollbar = ttk.Scrollbar(root, orient="vertical", command=tree.yview)
tree.configure(yscroll=scrollbar.set)
scrollbar.pack(side="right", fill="y")
tree.place(x=20,y=280)

connection.con.close()

l1=Label(root, text="Product ID", font=("Arial",12,"bold"), bg="white", fg="black").place(x=20,y=430)
e1=Entry(root,width=40)
e1.place(x=110,y=430 )
l2=Label(root, text="Price", font=("Arial",12,"bold"), bg="white", fg="black").place(x=20,y=470)
e2=Entry(root,width=40)
e2.place(x=110,y=470 )

btnsearch=Button(root,text="Search", bg="#f58220", fg="white",font=("Arial",12,"bold"),command=search).place(x=150,y=510 )


btn = Button(root, text="Approved", bg="#f58220", fg="white", font=("Arial",12,"bold"), width=25, command=update)
btn.place(x=60,y=560)



root.mainloop()