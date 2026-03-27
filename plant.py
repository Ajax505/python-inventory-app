import subprocess
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import tkinter.messagebox as msg
# Ensure connection.py exists in your directory
import connection 

root = Tk()
root.geometry("400x700+400+0")
root.title("Plant Store")
root.configure(bg="#1e1e2f")
root.resizable(False, False)

# -------- FUNCTIONS --------

def go_back():
    root.destroy()
    # Ensure explore.py exists
    subprocess.Popen(["python", "explore.py"])

def buy():
    # Get values from Comboboxes and Spinbox
    capacity = capacity_box.get()
    fuel = fuel_box.get()
    qty = quantity.get()
    
    # Static values from the UI labels
    p_name = "Lister Generator Plant"
    p_price = "$125"
    p_desc = "Soundproofing and fuel efficiency"

    if capacity == "" or fuel == "":
        msg.showinfo("Selection Required", "Please choose power capacity and fuel type.")
    else:
        try:
            # Note: Ensure your 'sales' table columns match these 5 inputs
            connection.cur.execute('''
            INSERT INTO sales(productname, productprice, productdecription, productsize, productcolor)
            VALUES(?, ?, ?, ?, ?)
            ''', (p_name, p_price, p_desc, capacity, fuel)) # Using capacity/fuel as size/color for now

            connection.con.commit()
            msg.showinfo("Success", f"Order Placed!\n{qty} unit(s) of {p_name} ({capacity})")

        except Exception as e:
            msg.showerror("Database Error", f"An error occurred: {e}")

# -------- HEADER --------

header = Frame(root, bg="#ff7a00", height=80, width=400)
header.place(x=0, y=0)

title = Label(header, text="Plant Page", bg="#ff7a00",
              fg="white", font=("Arial", 18, "bold"))
title.place(x=140, y=25)

back_btn = Button(header, text="←", bg="#ff7a00", fg="white",
                  font=("Arial", 16, "bold"), bd=0,
                  command=go_back)
back_btn.place(x=10, y=20)

# -------- PRODUCT CARD --------

card = Frame(root, bg="white", width=340, height=500)
card.place(x=30, y=120)

# Plant Image - Wrapped in try/except in case image is missing
try:
    plantimg = Image.open("images/plantslide.png")
    plantimg = plantimg.resize((170, 170))
    plantphoto = ImageTk.PhotoImage(plantimg)
    img_label = Label(card, image=plantphoto, bg="white")
    img_label.image = plantphoto # Keep a reference
    img_label.place(x=85, y=10)
except:
    Label(card, text="[Image Missing]", bg="grey").place(x=120, y=70)

# Product Name
Label(card, text="Lister Generator Plant",
      font=("Arial", 16, "bold"), bg="white").place(x=60, y=190)

# Price
price_display = Label(card, text="$125", font=("Arial", 18, "bold"),
                      fg="#ff7a00", bg="white")
price_display.place(x=140, y=220)

# Description
desc_text = "Soundproofing and fuel efficiency. Suitable for industrial and home use."
description = Message(card, text=desc_text, width=280,
                      bg="white", fg="gray", font=("Arial", 10))
description.place(x=30, y=260)

# -------- OPTIONS --------

Label(card, text="Power Capacity", bg="white", font=("Arial", 10, "bold")).place(x=30, y=330)
capacity_options = ["5 KVA", "10 KVA", "12.5 KVA", "25 KVA"]
capacity_box = ttk.Combobox(card, values=capacity_options, width=10, state="readonly")
capacity_box.place(x=30, y=360)

Label(card, text="Fuel Type", bg="white", font=("Arial", 10, "bold")).place(x=180, y=330)
fuel_options = ["Diesel", "Petrol"]
fuel_box = ttk.Combobox(card, values=fuel_options, width=10, state="readonly")
fuel_box.place(x=180, y=360)

Label(card, text="Quantity", bg="white", font=("Arial", 10, "bold")).place(x=140, y=400)
quantity = Spinbox(card, from_=1, to=5, width=5)
quantity.place(x=150, y=430)

Label(card, text="● In Stock", fg="green", bg="white", font=("Arial", 10, "bold")).place(x=130, y=460)

# -------- BUY BUTTON --------

btn = Button(root, text="Add to Cart", bg="#f58220", fg="white",
             font=("Arial", 12, "bold"), width=25, command=buy)
btn.place(x=60, y=640)

root.mainloop()