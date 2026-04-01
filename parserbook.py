class Book:
    def __init__(self):
        self.filename = ""
        self.sentences = []
        self.lines_per_page = 15

    def parse(self, file, page):
        sentences = open(file, "r").read().split("\n")

        start = (page - 1) * self.lines_per_page
        end = start + self.lines_per_page

        return sentences[start:end]

    def calculate(self):
        pass

    def nextpage(self):
        pass
