from tkinter import *
root=Tk()
root.title=('ACP')
root.geometry('400x300')
lbl=Label(text="Let's find the product!",fg="white",bg="blue",height=1,width=1)
One_lbl=Label(text="Number",bg="light blue")
Two_lbl=Label(text="Number",bg="beige")
One_entry=Entry()
Two_entry=Entry()
def display():
    One = int(One_entry.get())   
    Two = int(Two_entry.get()) 
    global message
    message="Welcome to the Application!" 
    post="\nThe product is: "
    answer=One*Two
    text_box.insert(END, message)
    text_box.insert(END, post)
    text_box.insert(END, answer)
text_box= Text(height=3)
btn=Button(text="Begin", command=display, height=1, bg="orchid", fg="black")
lbl.pack()
text_box.pack()
One_entry.pack()
One_lbl.pack()
Two_entry.pack()
Two_lbl.pack()
btn.pack()
root.mainloop()