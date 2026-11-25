from tkinter import *
from PIL import ImageTk,Image
from tkinter import messagebox
def handle_login():
    email=email_input.get()
    password=passowrd_input.get()
    if email=="shoaib@gmail.com":
        messagebox.showinfo("yayy","Login Succeful")
    else:
        messagebox.showinfo("error","Login fail")

root=Tk()
root.title("I'm Shoaib")
root.iconbitmap('favicon.ico')
root.geometry("350x500")
root.configure(background='#0096DC')
img=Image.open("flip.jpg")
resize=img.resize((70,70))
img=ImageTk.PhotoImage(resize)
image_lable=Label(root,image=img)
image_lable.pack(pady=(10,10))
text_label=Label(root,text="Flipkart",fg='white',bg='#0096DC')
text_label.pack()
text_label.config(font=("verdana",24))

email_abel=Label(root,text="Enter Email",fg="white",bg="#0096DC")
email_abel.pack()
email_abel.config(font=("verdana",24))

email_input=Entry(root,width=50)
email_input.pack(ipady=6,pady=(1,15))

passowrd_lable=Label(root,text="Enter Password", fg="white",bg='#0096DC')
passowrd_lable.pack(pady=(20,5))
passowrd_lable.config(font=("verdana",12))

passowrd_input=Entry(root,width=50)
passowrd_input.pack(ipady=6,pady=(1,15))

login_btn=Button(root,text="login Here",bg="white",fg="black",width=30,height=3,command=handle_login)
login_btn.pack(pady=(10,20))
login_btn.config(font=("verdana",10))
root.mainloop()