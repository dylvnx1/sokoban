import pyxel
import os

width = 240
height = 180
hud_height = 50     #pour eviter de superposer le texte et la grille

class App:

    size = 16
    def __init__(self):
        self.niveau = 1
        self.couts = 0
        self.mvts = 0
        self.victoire = False   #initialisation a False
        self.fin_jeu = False

        self.niveaux()

        self.size = 16
        pyxel.init(width, height, title="GAME", fps=60, display_scale=2)
        pyxel.run(self.update, self.draw)



    def niveaux(self):
        dossier = os.path.dirname(__file__)

        with open(os.path.join(dossier, f"niveaux/niveau{self.niveau}.txt"), "r") as file:
            self.level = [line.rstrip("\n") for line in file]

        self.grille = [] #  liste vide et self range le jeu et update + draw puissent sen servir + tard
        for ligne in self.level:
            self.grille.append(list(ligne))

        # Initialisation des positions
        self.joueur = None
        self.caisses = []
        self.cibles = []
        self.couts = 0
        self.mvts = 0
        self.victoire = False
        

        #parcours la grille
        for y in range(len(self.grille)): # cut le texte en case separer et append ajoute la ligne decouper a la fin du selfgrille
            for x in range(len(self.grille[y])):

                case = self.grille[y][x]

                if case == "@" or case == "+": #enregistrer coord joueur si on a un joueur ou si joueur sur cible
                    self.joueur = (x, y)

                if case == "$" or case == "*": #ajouter coord caisse si caisse ou caisse sur cible
                    self.caisses.append((x, y))

                if case == "." or case == "*" or case == "+": #si on a une cible, caisse sur cible ou joueur sur cible, on ajoute coord
                    self.cibles.append((x, y))

                if case in ["@", "$", "*", "+", "."]:
                    self.grille[y][x] = " "

        
        print("oueur :", self.joueur)
        print("caisses :", self.caisses)
        print("cibles :", self.cibles)
        print("grille :", self.grille)


    def update(self):
        if pyxel.btnp(pyxel.KEY_ESCAPE): #echap pour leave le jeu
            pyxel.quit()

        if pyxel.btnp(pyxel.KEY_R):
            self.niveaux()

        if pyxel.btnp(pyxel.KEY_UP):
            self.deplacer_joueur(0, -1) #vers le haut (cf PDF cours)

        if pyxel.btnp(pyxel.KEY_DOWN):
            self.deplacer_joueur(0, 1) #vers le bas

        if pyxel.btnp(pyxel.KEY_RIGHT):
            self.deplacer_joueur(1, 0) #vers droite

        if pyxel.btnp(pyxel.KEY_LEFT):
            self.deplacer_joueur(-1, 0) #vers gauche

        if not self.victoire and self.test_victoire():
            self.victoire = True    #condition fausse donc si le joueur n'a pas encore gagne => faux, le joueur a gagne
            print("partie gagnee!")

            if self.niveau < 3:
                self.niveau+=1
                self.niveaux()
            else:
                self.fin_jeu = True




    def draw(self):
        pyxel.cls(0)

        decalage_x = (width - len(self.grille[0]) * self.size) // 2
        decalage_y = hud_height + (height - hud_height - len(self.grille) * self.size) // 2


        for y in range(len(self.grille)): #self grille et pas lvl car c grille qui va changer pas lvl
            for x in range(len(self.grille[y])):
                case = self.grille[y][x]
                if case == "#":
                    couleur = 11
                else:
                    couleur = 5
                pyxel.rect(decalage_x+x * self.size, decalage_y+y * self.size, self.size, self.size, couleur)

            for x, y in self.cibles:
                pyxel.rect(decalage_x+x * self.size,decalage_y+ y * self.size, self.size, self.size, 2)


            for x, y in self.caisses:
                pyxel.rect(decalage_x+x * self.size,decalage_y+ y * self.size, self.size, self.size, 4)


            if self.joueur is not None:
                x,y = self.joueur
                pyxel.rect(decalage_x+x * self.size, decalage_y+y * self.size, self.size, self.size, 9)


            if self.fin_jeu:
                pyxel.cls(0)
                pyxel.text(35, 50, "!!!!", 8)
                pyxel.text(15, 65, "Jeu fini avec succes en "+str(self.couts)+" couts!", 8)
            elif self.victoire:
                pyxel.text(7, 7, "NIVEAU termine avec succes !", 8)


        
        pyxel.text(5, 5, "niveau : " + str(self.niveau)+"/3", 8)
        pyxel.text(5, 15, "mouvements : " + str(self.mvts), 8)
        pyxel.text(5, 25, "couts : " + str(self.couts), 8)
        pyxel.text(5, 35, "R : recommencer   ECHAP : quitter", 8)
        

    def deplacer_joueur(self,dx,dy):
        x,y = self.joueur
        pos_joueur_x = x+dx  #on actualise la position du joueur
        pos_joueur_y = y+dy


        if (pos_joueur_y < 0 or pos_joueur_y >= len(self.grille) or pos_joueur_x < 0 or pos_joueur_x >= len(self.grille[pos_joueur_y])):
            return  #attention a ne pas sorir de la grille

        if self.grille[pos_joueur_y][pos_joueur_x] == "#":
            return      #on ne fait rien si c'est un mur

        if (pos_joueur_x, pos_joueur_y) in self.caisses:
            #dans le cas ou on a les caisses, on regarde si on peut bouger
            #attention, on ne peut pas passer par les caisses
            caisse_x = pos_joueur_x+dx  #pos derriere caisse
            caisse_y = pos_joueur_y+dy

            if (caisse_y < 0 or caisse_y >= len(self.grille) or caisse_x < 0 or caisse_x >= len(self.grille[caisse_y])):
                return

            if self.grille[caisse_y][caisse_x]=="#":
                return #mur ?... on fait rien

            if (caisse_x,caisse_y) in self.caisses:
                return  #deja caisse ? ... on peut pas pousser 2 caisses a la fois

            #si aucune contrainte
            self.caisses.remove((pos_joueur_x,pos_joueur_y))    #l'ancienne pos n'est plus
            self.caisses.append((caisse_x, caisse_y))  

            self.couts+=1   #nb poussees
        
        self.joueur = (pos_joueur_x,pos_joueur_y) #on deplace sinon
        self.mvts+=1    #cpt mouvements


    def test_victoire(self):
        for caisse in self.caisses:
            if caisse not in self.cibles:
                return False
        return True



App()