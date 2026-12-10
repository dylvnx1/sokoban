import pyxel
import os
import pygame
width = 400
height = 320
hud_height = 70     #pour eviter de superposer le texte et la grille
class App:
    size = 16
    def __init__(self):
        self.niveau = 1
        self.couts = 0
        self.mvts = 0
        self.victoire = False   #initialisation a False
        self.fin_jeu = False
        self.ecran = "titre"    # dis ou on est entre le menu et le niv1

        self.meilleurs_scores = {1:None, 2:None, 3:None}

        self.niveaux()
        self.size = 16
        pyxel.init(width, height, title="GAME", fps=60, display_scale=2)
        pyxel.load("my_resource.pyxres")
        pyxel.mouse(True)       # Pour voir la souris dans le menu
        pygame.mixer.init()
        pygame.mixer.music.load("music.ogg")
        pygame.mixer.music.play(-1)
        pyxel.run(self.update, self.draw)


    def scores_charger(self):
        try:
            with open("leaderboard.txt", "r", encoding="utf-8") as file:
                for ligne in file:
                    niveau, score = ligne.strip().split(";")
                    self.meilleurs_scores[int(niveau)] = int(score)

        except FileNotFoundError:
            pass

    def save_score(self):
        mon_current_score = self.mvts
        meilleur = self.meilleurs_scores[self.niveau]

        if meilleur is None or mon_current_score < meilleur:
            self.meilleurs_scores[self.niveau] = mon_current_score

            with open("leaderboard.txt", "w", encoding="utf-8") as file:
                for niveau in range(1, 4):
                    score = self.meilleurs_scores[niveau]
                    if score is not None:
                        file.write(f"{niveau};{score}\n")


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
        if self.ecran == "titre":                            #si on est sur l'accueil
            if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):           #si on clique
                if 150 <= pyxel.mouse_x <= 240 and 90 <= pyxel.mouse_y <= 110:   #si le clic est sur le bouton JOUER
                    self.ecran = "jeu" 
                    pyxel.mouse(False)                                             #on lance le jeu
            return                                     #sur l'accueil on fait rien d'autre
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
            self.save_score()
            print("PARTIE GAGNEE !")
            if self.niveau < 3:
                self.niveau+=1
                self.niveaux()
            else:
                self.fin_jeu = True



    def draw(self):
        pyxel.cls(0)
        if self.ecran == "titre": 
            pyxel.cls(1)
            pyxel.rectb(10, 10, 380, 260, 12)     
            pyxel.text(175, 35, "PYXEL PUSH", 10)        
            
            pyxel.rect(150, 90, 90, 30, 3)      #le fond du bouton
            pyxel.rectb(150, 90, 90, 30, 7)    #le contour du bouton
            pyxel.text(180, 100, "JOUER", 7) 

            pyxel.rect(75, 155, 250, 65, 6)      #le fond du bouton
            pyxel.text(95, 170, "FLECHES : DEPLACER", 1)
            pyxel.text(95, 185, "R : RECOMMENCER", 1)
            pyxel.text(95, 200, "ECHAP : QUITTER", 1)


            pyxel.text(130, 250, "CREE PAR : TRISTAN, LYDIE, DYLAN", 13)   
            return                           
        
        decalage_x = (width - len(self.grille[0]) * self.size) // 2
        decalage_y = hud_height + (height - hud_height - len(self.grille) * self.size) // 2
        for y in range(len(self.grille)): #self grille et pas lvl car c grille qui va changer pas lvl
            for x in range(len(self.grille[y])):
                case = self.grille[y][x]
                if case == "#":
                    pyxel.blt(decalage_x + x * self.size,decalage_y + y * self.size,0, 32, 0, 16, 16, 0)
                else:
                    pyxel.blt(decalage_x + x * self.size,decalage_y + y * self.size,0, 48, 0, 16, 16, 0)


        for x, y in self.cibles:
                pyxel.blt(decalage_x + x * self.size,decalage_y + y * self.size,0, 16, 16, 16, 16, 0)


        for x, y in self.caisses:
                pyxel.blt(decalage_x + x * self.size,decalage_y + y * self.size, 0, 0, 16, 16, 16, 0)


        if self.joueur is not None:
                x, y = self.joueur
                pyxel.blt(decalage_x + x * self.size,decalage_y + y * self.size,0, 48, 16, 16, 16, 0)
        
        
        if self.fin_jeu:
                pyxel.cls(1)
                pyxel.rectb(10, 10, 380, 260, 12)     
                pyxel.text(110, 80, "JEU FINI AVEC SUCCES, BRAVO !", 10)        
            
                pyxel.line(80, 110, 320, 110, 12)

                pyxel.text(140, 125, "COUPS : " + str(self.couts), 7)
                pyxel.text(140, 140, "MOUVEMENTS : " + str(self.mvts), 7)

                # pyxel.line(80, 160, 320, 110, 12)

                pyxel.text(150, 160, "LEADERBOARD", 12)

                for niveau in range(1,4):
                     score = self.meilleurs_scores[niveau]
                     if score is not None:
                          pyxel.text(140, 180 + niveau*20, "NIVEAU" + str(niveau)+ " : " + str(score) + "MOUVEMENTS", 7)
                return

        elif self.victoire:
                pyxel.text(125, 80, "NIVEAU FINI AVEC SUCCES, BRAVO !", 7)
                return
        

        pyxel.rect(0, 0, width, hud_height, 1) #creer rectangle en banniere 
        pyxel.line(0, hud_height - 1, width, hud_height - 1, 12)    #trace une ligne avec debut et fin
        pyxel.text(20, 15, "PYXEL PUSH", 12) #affiche le titre

        #niveau
        pyxel.rect(145, 8, 90, 45, 5)   #rectangle pour niveau
        pyxel.rectb(145, 8, 90, 45, 12) #bordure
        pyxel.text(155, 16, "NIVEAU", 7)
        pyxel.text(180, 32, str(self.niveau) + " / 3", 9)

        pyxel.text(255, 12, "MOUVEMENTS", 7)
        pyxel.text(345, 12, str(self.mvts), 11)

        pyxel.text(255, 40, "CAISSES POUSSEES", 7)
        pyxel.text(345, 40, str(self.couts), 9)

        pyxel.text(20, 42, "R : RECOMMENCER", 6)
        pyxel.text(20, 52, "ECHAP : QUITTER", 6)

        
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