import tkinter
screen=tkinter.Tk()
screen.geometry("600x600")
screen.title("Tkinter basics")
def login():
    print("test")
    
label1=tkinter.Label(screen,text="Username")
label2=tkinter.Label(screen,text="Password")
entry1=tkinter.Entry(screen)
entry2=tkinter.Entry(screen)
button1=tkinter.Button(screen,text="Login",command=login)
button2=tkinter.Button(screen,text="Cancel")
label1.grid(row=1,column=1)
label2.grid(row=2,column=1)
entry1.grid(row=1,column=2)
entry2.grid(row=2,column=2)
button1.grid(row=3,column=1)
button2.grid(row=3,column=2)

screen.mainloop()