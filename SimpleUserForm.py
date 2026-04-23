import openpyxl
from tkinter import *
from tkinter import messagebox

def register():
    bookName=bookNameE.get()
    bookGenre=bookGenreE.get()
    author=authorE.get()
    pub=publicationE.get()
    opin=opinionE.get()

    row=[bookName, author, bookGenre, pub, opin]

    workbook = openpyxl.load_workbook("books.xlsx")
    sheet= workbook.active
    sheet.append(row)
    workbook.save("books.xlsx")
    messagebox.showinfo("Saved", "You book has been saved!!")

book= Tk()
book.title("Book Registration ")
book.geometry("300x250")

bookNameL= Label(book, text="Book Title:")
bookNameL.pack()
bookNameE= Entry(book)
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

saveButton= Button(book, text="Save", command=register)
saveButton.pack()

book.mainloop()
