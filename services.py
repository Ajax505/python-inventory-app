from tkinter import *
import subprocess
top=Tk()

def hello():  
    print("hello!")  
def home():
    top.destroy()
    subprocess.Popen(["python", "signup.py"])
def about():
    root.destroy()
    subprocess.Popen(["python", "about.py"]) 

def services():
    top.destroy()
    subprocess.Popen(["python", "services.py"]) 

def contact():
    top.destroy()
    subprocess.Popen(["python", "contact.py"]) 
# create a toplevel menu  
menubar = Menu(top)  
menubar.add_command(label="Home", command=home)  
menubar.add_command(label="About", command=about)  
menubar.add_command(label="Services", command=services)  
menubar.add_command(label="Contact", command=contact)  
menubar.add_command(label="FAQ", command=hello)  
menubar.add_command(label="Quit", command=top.quit)  
top.geometry("500x700+400+0")
top.title("Services Page")
top.configure(bg="#acf")
top.resizable(False,False)
lbl=Label(top, text="Services Page", font=("sanserif",16,"bold"),bg="#acf")
lbl.pack(pady=10,side="top")
top.config(menu=menubar)  
top.mainloop()
