import openpyxl
from tkinter import *
from tkinter import messagebox

def register():
    bookName=bookNameE.get() # with this command the variable get the 
    bookGenre=bookGenreE.get()
    author=authorE.get()
    pub=publicationE.get()
    opin=opinionE.get()

    row=[bookName, author, bookGenre, pub, opin] #this is a dictionary that contains the different text that the user wrote

    workbook = openpyxl.load_workbook("books.xlsx") #thois part helps to append the infoirmation to the excel document
    sheet= workbook.active
    sheet.append(row)
    workbook.save("books.xlsx")
    messagebox.showinfo("Saved", "You book has been saved!!") #message showed when the button is pressed

book= Tk() #create the main window, below are the atributtes of the window
book.title("Book Registration ")
book.geometry("300x250")

bookNameL= Label(book, text="Book Title:") #It put text inthe window
bookNameL.pack()
bookNameE= Entry(book) #create a little box where the user can type info
bookNameE.pack()

authorL= Label(book, text="Author of the book:")
authorL.pack()
authorE= Entry(book)
authorE.pack()

bookGenreL= Label(book, text="Genre of the book:")
bookGenreL.pack()
bookGenreE= Entry(book)
bookGenreE.pack()

publicationL= Label (book, text="Year of publication:")
publicationL.pack()
publicationE= Entry(book)
publicationE.pack()

opinionL= Label(book, text="Rate the book:")
opinionL.pack()
opinionE= Entry(book)
opinionE.pack()

saveButton= Button(book, text="Save", command=register)#create the button and the command thing make the button run the register
saveButton.pack()

book.mainloop() #this makes the GUi show when i run the code