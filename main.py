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

class JeuSokoban:
    def __init__(self, matrice_initiale):
        # On copie la matrice ligne par ligne pour ne pas modifier l'originale
        self.grille = [ligne[:] for ligne in matrice_initiale]
        self.hauteur = len(self.grille)
        self.largeur = len(self.grille[0])
        self.joueur_pos = self.trouver_joueur()

    def trouver_joueur(self):
        """Parcourt la matrice pour trouver les coordonnées (x, y) du joueur."""
        for y in range(self.hauteur):
            for x in range(self.largeur):
                if self.grille[y][x] in ['@', '+']:
                    return [x, y]
        return [0, 0]

    def afficher(self):
        """Efface la console et affiche la matrice sous forme de texte."""
        os.system('cls' if os.name == 'nt' else 'clear')
        print("=== SOKOBAN ===")
        for ligne in self.grille:
            # On recolle les éléments de la liste pour faire une belle ligne de texte
            print("".join(ligne)) 
        print("\nTouches : Z (Haut), S (Bas), Q (Gauche), D (Droite) | A (Quitter)")

    def deplacer(self, dx, dy):
        """Gère la logique de déplacement du joueur et des caisses."""
        x, y = self.joueur_pos
        nx, ny = x + dx, y + dy
        
        dest = self.grille[ny][nx]
        
        if dest == '#':
            return
        
        if dest in ['$', '*']:
            nnx, nny = nx + dx, ny + dy
            dest_caisse = self.grille[nny][nnx]
            
            if dest_caisse not in [' ', '.']:
                return 
            
            self.grille[ny][nx] = ' ' if dest == '$' else '.'
            self.grille[nny][nnx] = '*' if dest_caisse == '.' else '$'

        case_actuelle = self.grille[y][x]
        self.grille[y][x] = ' ' if case_actuelle == '@' else '.'
        
        nouvelle_case = self.grille[ny][nx]
        self.grille[ny][nx] = '+' if nouvelle_case == '.' else '@'
        
        self.joueur_pos = [nx, ny]

    def est_victoire(self):
        """Vérifie s'il reste des caisses ($) non rangées dans la matrice."""
        for ligne in self.grille:
            if '$' in ligne:
                return False
        return True

    def jouer(self):
        """La boucle principale du jeu."""
        while not self.est_victoire():
            self.afficher()
            choix = input("Votre action : ").lower()
            
            if choix == 'z': self.deplacer(0, -1)
            elif choix == 's': self.deplacer(0, 1)
            elif choix == 'q': self.deplacer(-1, 0)
            elif choix == 'd': self.deplacer(1, 0)
            elif choix == 'a': 
                print("Vous avez quitté le jeu.")
                return
                
        self.afficher()
        print("\nFélicitations ! Vous avez rangé toutes les caisses !")


# --- Création du niveau sous forme de MATRICE (liste de listes) ---
niveau_matrice = [
    ['#', '#', '#', '#', '#', '#', '#'],
    ['#', ' ', ' ', ' ', ' ', ' ', '#'],
    ['#', ' ', '.', '$', '.', ' ', '#'],
    ['#', ' ', ' ', '@', ' ', ' ', '#'],
    ['#', ' ', ' ', ' ', ' ', ' ', '#'],
    ['#', '#', '#', '#', '#', '#', '#']
]

# Lancement du jeu en lui passant la matrice
mon_jeu = JeuSokoban(niveau_matrice)
mon_jeu.jouer()
    
