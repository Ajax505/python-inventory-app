import subprocess
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import tkinter.messagebox as msg
import connection

root = Tk()
root.geometry("400x700+400+0")
root.title("Explore Products")
root.configure(bg="white")
root.resizable(False, False)

def go_back():
    root.destroy()
    subprocess.Popen(["python", "explore.py"])
    print("Going back to the previous page...")
def buy():
    productprice=price.get()
    productname=title2.get()
    productdescription=desccription.get(1.0,"end")
    productsize=size_combobox.get()
    productcolor=color_combobox.get()

    if productsize=="" and productcolor=="":
        msg.showinfo("prompt","Please product size and color is compulsory")

    else:
        connection.con
        connection.cur
        connection.cur.execute('''
        insert into sales(productname,productprice,productdecription,productsize,productcolor)
        values(?,?,?,?,?) ''',(productname,productprice,productdescription,productsize,productcolor))
        connection.con.commit()
        connection.con.close()
        msg.showinfo("prompt","record submitted successfully")

Label(root, text="★★★★☆", bg="white", fg="gold",
      font=("Arial", 14)).place(x=20, y=260)

# The HEADER
header = Frame(root, bg="#0d4f5c", height=250, width=400)
header.place(x=0, y=0)

title = Label(header, text="car page", bg="#0d4f5c", fg="white", font=("Arial",16,"bold"))
title.place(x=20, y=20)

img = Image.open("images/car.png")
img = img.resize((150,150))
photo = ImageTk.PhotoImage(img)

image_label = Label(header, image=photo, bg="#0d4f5c")
image_label.place(x=140, y=80)

# Create a Label instead of a Text widget
price = Entry(root, bg="orange", fg="black", font=("Arial", 12, "bold"), width=7)
price.insert(0,"$125")
price.config(state=DISABLED)
price.place(x=300, y=230)


title2 = Entry(root, font=("Arial",14,"bold"), bg="white", relief="flat")
title2.insert(0,"Car")
title2.config(state=DISABLED)
title2.place(x=20, y=290)

desccription = Text(root,bg="white", fg="black", font=("sanserif",12),relief="flat")
desccription.insert(1.0,'Land Rover Range Rover Evoque Coupé\n' 
                     'might evoke a sense of nostalgia and classic style\n" "personal and stylish choice., ')
desccription.config(state=DISABLED)
desccription.place(x=20, y=320)

Label(root, text="In Stock", fg="green",
      bg="white", font=("Arial",10,"bold")).place(x=300,y=260)

# Size Dropdown (Left side)
Label(root, text="Size", bg="white", font=("Arial", 10, "bold")).place(x=20, y=420)
size_options = [40, 41, 42, 43]
size_combobox = ttk.Combobox(root, values=size_options, width=10) # Reduced width
size_combobox.place(x=20, y=450)

# Color Dropdown (Right side)
Label(root, text="Color", bg="white", font=("Arial", 10, "bold")).place(x=120, y=420)
color_options = ["Red", "Green", "Blue", "Yellow"]
color_combobox = ttk.Combobox(root, values=color_options, width=10) # Reduced width
color_combobox.place(x=120, y=450)

Label(root, text="Quantity", bg="white", font=("Arial",10,"bold")).place(x=250,y=420)

quantity = Spinbox(root, from_=1, to=10, width=5)
quantity.place(x=250,y=450)

btn = Button(root, text="Add to Cart", bg="#f58220", fg="white", font=("Arial",12,"bold"), width=25, command=buy)

btn.place(x=60,y=560)

back_btn = Button(header, text="←", bg="#0d4f5c", fg="white",
                  font=("Arial", 16, "bold"), bd=0,
                  activebackground="#0d4f5c", cursor="hand2",
                  command=go_back)
back_btn.place(x=340, y=15)


root.mainloop()