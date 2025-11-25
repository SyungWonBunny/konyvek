import tkinter as tk
from tkinter import messagebox
from dd_module import DDBook, dd_format_text


class DDApp:
    def __init__(self):
        self.books = []

        self.root = tk.Tk()
        self.root.title("DD Book Manager")
        self.root.geometry("400x400")

        self.setup_ui()

    def setup_ui(self):
        frame = tk.Frame(self.root)
        frame.pack(pady=10)

        tk.Label(frame, text="Title").grid(row=0, column=0)
        self.entry_title = tk.Entry(frame)
        self.entry_title.grid(row=0, column=1)

        tk.Label(frame, text="Author").grid(row=1, column=0)
        self.entry_author = tk.Entry(frame)
        self.entry_author.grid(row=1, column=1)

        tk.Label(frame, text="Year").grid(row=2, column=0)
        self.entry_year = tk.Entry(frame)
        self.entry_year.grid(row=2, column=1)

        tk.Button(self.root, text="Add Book",
                  command=self.add_book).pack(pady=5)

        self.listbox = tk.Listbox(self.root)
        self.listbox.pack(pady=10, fill=tk.BOTH, expand=True)

        tk.Button(self.root, text="Show Details",
                  command=self.show_details).pack(pady=5)

        tk.Button(self.root, text="Delete Book",
                  command=self.delete_book).pack(pady=5)


    def add_book(self):
        title = self.entry_title.get()
        author = self.entry_author.get()
        year = self.entry_year.get()

        if not title or not author or not year:
            return

        book = DDBook(title, author, year)
        self.books.append(book)
        self.listbox.insert(tk.END, book.title)

        self.entry_title.delete(0, tk.END)
        self.entry_author.delete(0, tk.END)
        self.entry_year.delete(0, tk.END)

    def show_details(self):
        selected = self.listbox.curselection()
        if not selected:
            return

        index = selected[0]
        book = self.books[index]

        window = tk.Toplevel(self.root)
        window.title("Book Details")

        label = tk.Label(window, text=dd_format_text(book.info()))
        label.pack(padx=20, pady=20)

    def delete_book(self):
        selected = self.listbox.curselection()
        if not selected:
            return

        index = selected[0]
        self.listbox.delete(index)
        self.books.pop(index)

    def run(self):
        self.root.mainloop()