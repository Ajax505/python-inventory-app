import subprocess
from tkinter import *
from PIL import Image, ImageTk

# Function to open lamp page
def open_lamp():
    subprocess.Popen(["python", "lamp.py"])

root = Tk()
root.geometry("400x700+400+0")
root.title("Dashboard")
root.configure(bg="#fff")
root.resizable(False, False)

def open_explore():
    root.destroy()
    subprocess.Popen(["python", "explore.py"])

def open_plant():
    root.destroy()
    subprocess.Popen(["python", "plant.py"])
    
# First Image
image = Image.open("images/pic.png")
image = image.resize((50, 50), Image.LANCZOS)
photo = ImageTk.PhotoImage(image)

ltr = Label(root, image=photo, bg="#fff")
ltr.image = photo
ltr.place(x=340, y=40)

# Second Image
image1 = Image.open("images/pic2.png")
image1 = image1.resize((40, 30), Image.LANCZOS)
photo1 = ImageTk.PhotoImage(image1)

# slide Image
slide = Image.open("images/slide.jpeg")
slide = slide.resize((300, 200), Image.LANCZOS)
slide1 = ImageTk.PhotoImage(slide)

# music Image
music = Image.open("images/music.png")
music = music.resize((50, 40), Image.LANCZOS)
music1 = ImageTk.PhotoImage(music)

# gadget Image
gadget = Image.open("images/gadget.png")
gadget = gadget.resize((50, 40), Image.LANCZOS)
gadget1 = ImageTk.PhotoImage(gadget)

# game Image
game = Image.open("images/game.png")
game = game.resize((50, 40), Image.LANCZOS)
game1 = ImageTk.PhotoImage(game)

# property Image
property = Image.open("images/property.png")
property = property.resize((50, 40), Image.LANCZOS)
property1 = ImageTk.PhotoImage(property)

# plant Image
plant = Image.open("images/plant.png")
plant = plant.resize((50, 80), Image.LANCZOS)
plant1 = ImageTk.PhotoImage(plant)

# lamp Image
lamp = Image.open("images/lamp.png")
lamp = lamp.resize((50, 80), Image.LANCZOS)
lamp1 = ImageTk.PhotoImage(lamp)

# chair Image
chair = Image.open("images/chair.png")
chair = chair.resize((50, 80), Image.LANCZOS)
chair1 = ImageTk.PhotoImage(chair)

ltr1 = Button(root, image=photo1, bg="#fff", relief="flat")
ltr1.image = photo1
ltr1.place(x=340, y=100)

# Text Labels
Label(root, text="Welcome back", bg="#fff", font=("Arial", 12)).place(x=10, y=10)
Label(root, text="Samantha William", bg="#fff", font=("Arial", 14, "bold")).place(x=10, y=40)

e1 = Entry(root, width=50, bg="#d1d5db", relief="flat")
e1.insert(0, "Searching for item")
e1.place(x=10, y=110)

lslide = lslide = Button(root, image=slide1, bg="#fff", relief="flat", command=open_explore)
lslide.image = slide1
lslide.place(x=50, y=150)

middle = Frame(root, height=100, width=400, bg="white")

# music widget 
lmusic = Button(middle, image=music1, bg="#fff", relief="flat")
lmusic.image = music1
lmusic.place(x=50, y=10)

# gadget widget
lgadget = Button(middle, image=gadget1, bg="#fff", relief="flat")
lgadget.image = gadget1
lgadget.place(x=100, y=10)

# game widget
lgame = Button(middle, image=game1, bg="#fff", relief="flat")
lgame.image = game1
lgame.place(x=150, y=10)

# property widget
lproperty = Button(middle, image=property1, bg="#fff", relief="flat")
lproperty.image = property1
lproperty.place(x=200, y=10)

middle.place(x=50, y=350)

bottom = Frame(root, height=500, width=400, bg="white")

section = Label(bottom, text="Best Seller", bg="white", fg="black", font=("Arial", 16, "bold"))
section.place(x=0, y=0)

# plant widget 
lplant = Button(bottom, image=plant1, bg="#fff", relief="flat")
lplant.image = plant1
lplant.place(x=20, y=50)

# lamp widget (OPENS lamp.py)
llamp = Button(bottom, image=lamp1, bg="#fff", relief="flat", command=open_lamp)
llamp.image = lamp1
llamp.place(x=80, y=50)

# llamp = Button(bottom, image=lamp1, bg="#fff", relief="flat", command=open_lamp)
# llamp.image = lamp1
# llamp.place(x=80, y=50)

# chair widget 
lchair = Button(bottom, image=chair1, bg="#fff", relief="flat")
lchair.image = chair1
lchair.place(x=140, y=50)

bottom.place(x=50, y=500)

root.mainloop()