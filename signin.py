from tkinter import * 
import tkinter.messagebox as message
import connection as connect
import subprocess
def dashboard():
    subprocess.Popen(["python","dashboard.py"])
def signin():
    username=ent1.get()
    password=ent2.get()
    if username=="" or password=="":
        message.showerror("Error","Please enter your username and password")
    elif username=="ur" or password=="" :
        message.showinfo("Prompt", "Unauthorized username or password")
        return
    connect.con
    connect.cur.execute(''' 
    select * from users WHERE username=? and password=?''',(username,password))
    result=connect.cur.fetchone()
    if result:
        message.showinfo("Prompt","Login successful")
        top.destroy()
        dashboard()
    else:
        message.showinfo("Alert","UNAUthorized Access")
        connect.con.close()
    
top=Tk()
top.geometry('400x700+400+0')
top.title("Sign in page")
top.resizable(0,0)
top.configure(bg="#acf")
frame=Frame(top, height=500, width=500, padx=10, pady=150,bg="#acf")
lbl=Label(frame, text="Sign in", font=("sanserif",16,"bold"),bg="#acf")
lbl.grid(row=0, column=3)

lbl1=Label(frame, text="UserName: ", font=("sanserif",16,"bold"),bg="#acf")
lbl1.grid(row=1, column=0)
ent1=Entry(frame,width=40,relief="flat")
ent1.grid(row=1, column=3 )

lbl2=Label(frame, text="Password: ", font=("sanserif",16,"bold"),bg="#acf")
lbl2.grid(row=2, column=0)
ent2=Entry(frame,width=40,relief="flat", show="*")
ent2.grid(row=2, column=3 )

btn=Button(frame,text="Sign in", font=("sanserif",12),bg="#000",fg="#fff", width=10, command=signin)
btn.grid(row=3, column=3, sticky=W, pady=20)

btn1=Button(frame,text="Cancel", font=("sanserif",12),bg="#000",fg="#fff", width=10, command=top.destroy)
btn1.grid(row=3, column=3, sticky=E)

frame.grid()
top.mainloop()
