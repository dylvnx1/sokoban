import pyxel
import os

class App:

    size = 16
    def __init__(self):
        dossier = os.path.dirname(__file__)
        with open(os.path.join(dossier, "level1.txt"), "r") as file:
            self.level = [line.rstrip("\n") for line in file]

        self.size = 16
        pyxel.init(480, 480, title="GAME", fps=60)
        pyxel.run(self.update, self.draw)
        
    def update(self):
        if pyxel.btnp(pyxel.KEY_Q):
            pyxel.quit()

    def draw(self):
        pyxel.cls(0)
        for y in range(len(self.level)):
            for x in range(len(self.level[y])):
                case = self.level[y][x]
                if case == ".":
                    pyxel.rect(x*self.size, y*self.size, self.size, self.size, 2)
                elif case == "#":
                    pyxel.rect(x*self.size, y*self.size, self.size, self.size, 11)
                elif case == "$":
                    pyxel.rect(x*self.size, y*self.size, self.size, self.size, 4)
                elif case == "@":
                    pyxel.rect(x*self.size, y*self.size, self.size, self.size, 9)
                else:
                    pyxel.rect(x*self.size, y*self.size, self.size, self.size, 5)
App()