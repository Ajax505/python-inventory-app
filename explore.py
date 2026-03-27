import subprocess
from tkinter import *
from PIL import Image, ImageTk


root = Tk()
root.geometry("400x700+400+0")
root.title("Explore Products")
root.configure(bg="#082033")
root.resizable(False, False)

def open_lamp():
    root.destroy()
    subprocess.Popen(["python", "lamp.py"])

head=Label(text="Explore",bg="#082033", fg="white", font=("Arial",16,"bold"))
head.place(x=30, y=20)

# exploreicon Image
def go_dashboard():
    root.destroy()
    subprocess.Popen(["python", "dashboard.py"])

exploreicon = Image.open("images/exploreicon.png")
exploreicon = exploreicon.resize((50, 50), Image.LANCZOS)
exploreicon1 = ImageTk.PhotoImage(exploreicon)

dashboard_btn = Button(root, image=exploreicon1, bg="white", relief="flat", command=go_dashboard)
dashboard_btn.place(x=300, y=20)
# lampslide Image
lampslide = Image.open("images/lampslide.png")
lampslide = lampslide.resize((200, 150), Image.LANCZOS)
lampslide1 = ImageTk.PhotoImage(lampslide)

# lcar Image
lcar = Image.open("images/car.png")
lcar = lcar.resize((200, 150), Image.LANCZOS)
lcar1 = ImageTk.PhotoImage(lcar)

# lplantslide Image
lplantslide = Image.open("images/plantslide.png")
lplantslide = lplantslide.resize((200, 150), Image.LANCZOS)
lplantslide1 = ImageTk.PhotoImage(lplantslide)

# lexploreicon = Label(root, image=exploreicon1,relief="flat",bg="#082033")
# lexploreicon.image = exploreicon1 
# lexploreicon.place(x=300, y=30)

find=Label(text="Find product easier here..",bg="#082033", fg="white", font=("Arial",12,"bold"))
find.place(x=30, y=50)

win=Frame(root, height=700, width=350,bg="#082033")
llampslide = Button(win, image=lampslide1,relief="flat",bg="gray", command=lampslide)
llampslide.image = lampslide1 
llampslide.place(x=30, y=0)
llamp=Label(win,text="Lamp", font=("Arial",16,"bold"),bg="gray", fg="black",width=15).place(x=30,y=160)

lcar = Button(win, image=lcar1,relief="flat",bg="gray")
lcar.image = lcar1
lcar.place(x=30, y=200)
lcar=Label(win,text="Car", font=("Arial",16,"bold"),bg="gray", fg="black",width=15).place(x=30,y=360)

lplantslide = Button(win, image=lplantslide1,relief="flat",bg="gray")
lplantslide.image = lplantslide1
lplantslide.place(x=30, y=400)
lplantslide=Label(win,text="Plant", font=("Arial",16,"bold"),bg="gray", fg="black",width=15).place(x=30,y=560)

win.place(x=50,y=100)
root.mainloop()