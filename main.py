import pygame
import parserbook
import os

pygame.init()
pygame.font.init()
window = pygame.display.set_mode((1200, 600))

file = "file"

p = parserbook.Book()
def write(text, x, y, color, size=30):
    font = pygame.font.SysFont('Verdana', size)
    text_surface = font.render(text, True, color)
    window.blit(text_surface, (x, y))


class Button:
    def __init__(self, x, y, width, height, text, color, function, textcolor, args=list()):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.text = text
        self.color = color
        self.function = function
        self.textcolor = textcolor
        self.args = args
    def draw(self):
        pygame.draw.rect(window, self.color, [self.x, self.y, self.width, self.height])
        write(self.text, self.x, self.y, self.textcolor)

    def update(self):
        self.mousecords = pygame.mouse.get_pos()
        self.mouseclick = pygame.mouse.get_pressed()
        if self.x < self.mousecords[0] < self.x + self.width and self.y < self.mousecords[1] < self.y + self.height and self.mouseclick[0]:
            if self.args == []:
                self.function()
            else:
                self.function(*self.args)



def fileswitch(a):
    global file
    file = a
    print(file)
    p.fileopen = open(file, "r")


def getallfiles():
    return os.listdir()


print(getallfiles())


def change():
    button_list = []
    bunning = True
    for e, file in enumerate(getallfiles()):
        button = Button(400, e * 100 + 100, 350, 40, f"open {file}", (128, 128, 128), fileswitch, (255, 255, 255), [file])
        button_list.append(button)
    while bunning:
        window.fill((255, 255, 255))
        for button in button_list:
            button.update()
            button.draw()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                bunning = False
        pygame.display.update()


change()
running = True
page = 1
stuff = p.parse(file, page)
clock = pygame.time.Clock()
while running:
    clock.tick(10)
    window.fill((255, 255, 255))
    write(f"Reading from: {file}", 400, 50, (0, 0, 0), 50)
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        if page == 1:
            change()
        else:
            page -=1
        stuff = p.parse(file, page)
    if keys[pygame.K_RIGHT]:
        page += 1
        stuff = p.parse(file, page)
    for e,i in enumerate(stuff):
        write(i, 100, 125+ (e*30), (0, 0, 0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            running = False
    pygame.display.update()
