from tkinter import *
T=Tk()#create a window
T.title("Sample Window")
T.geometry("300x300")
L=Label(text="Hello user",fg="blue",bg='green')
B=Button(text="Click me",bg="red",fg="yellow")
E=Entry(fg="white",bg='black',width=50)
L.pack()
B.pack()
E.pack()
T.mainloop()