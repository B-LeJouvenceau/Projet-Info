# -*- coding: utf-8 -*-
"""
Created on Wed Apr 22 14:41:06 2026

@author: bapti
"""
import numpy as np


# A = np.zeros((7,7))
# x,y = 0,0
# X = (x,y)
# A[x][y] = 1


# while True: 
#     print(A)
#     A[y][x] = 0
#     choix = input("Votre action : ").lower()
#     if choix == 'z' and y > 0:
#         y = y - 1
#     elif choix == 's' and y< 7 - 1:
#         y = y + 1
#     elif choix == 'q' and x > 0:
#         x = x - 1
#     elif choix == 'd' and x < 7- 1:
#         x = x +  1  
#     elif choix == 'a':
#         print("Fin du jeu !")
#         break
#     A[y][x] = 1

import os


class Joueur:
    def __init__(self, x, y): # Pour l'instant, le joueur est défini par ses coordonnées 
        self.x = x
        self.y = y

    def deplacer(self, dx, dy): 
        """Met à jour les coordonnées du joueur."""
        self.x += dx
        self.y += dy


class Boite:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def deplacer(self, dx, dy):
        """Met à jour les coordonnées de la boîte."""
        self.x += dx
        self.y += dy



class Terrain:
    def __init__(self, matrice):
        self.hauteur = len(matrice)
        self.largeur = len(matrice[0])
        
        # Les éléments fixes (stockés sous forme de coordonnées (x, y))
        self.murs = []
        self.cibles = []
        
        # Les éléments mobiles
        self.boites = []
        self.joueur = None

        # --- Lecture de la matrice pour créer les objets ---
        for y in range(self.hauteur):
            for x in range(self.largeur):
                case = matrice[y][x]
                if case == '#':
                    self.murs.append((x, y))
                elif case == '.':
                    self.cibles.append((x, y))
                elif case == '$':
                    self.boites.append(Boite(x, y))
                elif case == '*': # Boîte déjà sur une cible
                    self.boites.append(Boite(x, y))
                    self.cibles.append((x, y))
                elif case == '@':
                    self.joueur = Joueur(x, y)
                elif case == '+': # Joueur déjà sur une cible
                    self.joueur = Joueur(x, y)
                    self.cibles.append((x, y))

    def get_boite_a(self, x, y):
        """Cherche s'il y a une boîte à ces coordonnées et la renvoie."""
        for boite in self.boites:
            if boite.x == x and boite.y == y:
                return boite
        return None # Aucune boîte trouvée

    def tenter_deplacement(self, dx, dy):
        """Vérifie les règles du jeu avant de déplacer les objets."""
        nx = self.joueur.x + dx
        ny = self.joueur.y + dy

        # 1. Est-ce que le joueur fonce dans un mur ?
        if (nx, ny) in self.murs:
            return # On annule tout

        # 2. Est-ce que le joueur pousse une boîte ?
        boite = self.get_boite_a(nx, ny)
        if boite:
            # Où la boîte va-t-elle atterrir ?
            nnx = nx + dx
            nny = ny + dy
            
            # La boîte est bloquée par un mur OU par une autre boîte
            if (nnx, nny) in self.murs or self.get_boite_a(nnx, nny):
                return # On annule tout
                
            # Si le chemin est libre, on déplace la boîte
            boite.deplacer(dx, dy)

        # 3. Si on est arrivé jusqu'ici, le joueur peut se déplacer
        self.joueur.deplacer(dx, dy)

    def est_victoire(self):
        """Vérifie si toutes les boîtes sont sur des cibles."""
        for boite in self.boites:
            # Si les coordonnées d'une seule boîte ne sont pas dans la liste des cibles
            if (boite.x, boite.y) not in self.cibles:
                return False
        return True

    def afficher(self):
        """Dessine la carte en superposant les éléments."""
        os.system('cls' if os.name == 'nt' else 'clear')
        print("=== SOKOBAN (Version Multi-Classes) ===")
        
        for y in range(self.hauteur):
            ligne = ""
            for x in range(self.largeur):
                pos = (x, y)
                boite = self.get_boite_a(x, y)

                # On vérifie ce qui se trouve à cette position (ordre de priorité)
                if self.joueur.x == x and self.joueur.y == y:
                    ligne += "+" if pos in self.cibles else "@"
                elif boite:
                    ligne += "*" if pos in self.cibles else "$"
                elif pos in self.murs:
                    ligne += "#"
                elif pos in self.cibles:
                    ligne += "."
                else:
                    ligne += " "
            print(ligne)
        print("\nTouches : Z (Haut), S (Bas), Q (Gauche), D (Droite) | A (Quitter)")

    def jouer(self):
        """La boucle de jeu classique."""
        while not self.est_victoire():
            self.afficher()
            choix = input("Votre action : ").lower()
            
            if choix == 'z': self.tenter_deplacement(0, -1)
            elif choix == 's': self.tenter_deplacement(0, 1)
            elif choix == 'q': self.tenter_deplacement(-1, 0)
            elif choix == 'd': self.tenter_deplacement(1, 0)
            elif choix == 'a': 
                print("Fin de la partie.")
                return
                
        self.afficher()
        print("\nFélicitations ! Niveau terminé !")


