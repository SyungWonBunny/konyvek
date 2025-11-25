class DDBook:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def info(self):
        return f"Title: {self.title}\nAuthor: {self.author}\nYear: {self.year}"


def dd_format_text(text):
    return f"--- BOOK INFO ---\n{text}\n--------------------"


def demo_random_functions():
    return "This is a demo function from dd_module!"