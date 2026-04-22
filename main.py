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
    def __init__(self, carte_initiale):
        # On découpe le texte en une liste de lignes, et chaque ligne en liste de caractères (matrice 2D)
        self.grille = [list(ligne) for ligne in carte_initiale.strip('\n').split('\n')]
        self.hauteur = len(self.grille)
        self.largeur = len(self.grille[0])
        self.joueur_pos = self.trouver_joueur()

    def trouver_joueur(self):
        """Parcourt la grille pour trouver les coordonnées (x, y) du joueur."""
        for y in range(self.hauteur):
            for x in range(self.largeur):
                if self.grille[y][x] in ['@', '+']:
                    return [x, y]
        return [0, 0]

    def afficher(self):
        """Efface la console et affiche la grille mise à jour."""
        os.system('cls' if os.name == 'nt' else 'clear')
        print("=== SOKOBAN ===")
        for ligne in self.grille:
            print("".join(ligne))
        print("\nTouches : Z (Haut), S (Bas), Q (Gauche), D (Droite) | A (Quitter)")

    def deplacer(self, dx, dy):
        """Gère la logique de déplacement du joueur et des caisses."""
        x, y = self.joueur_pos
        nx, ny = x + dx, y + dy # Nouvelle position souhaitée pour le joueur
        
        dest = self.grille[ny][nx] # Ce qu'il y a sur la case de destination
        
        # 1. Si on fonce dans un mur, on annule le déplacement
        if dest == '#':
            return
        
        # 2. Si on pousse une caisse ($) ou une caisse sur une cible (*)
        if dest in ['$', '*']:
            nnx, nny = nx + dx, ny + dy # Position où la caisse va atterrir
            dest_caisse = self.grille[nny][nnx]
            
            # La caisse ne bouge que si la case derrière elle est vide (' ') ou une cible ('.')
            if dest_caisse not in [' ', '.']:
                return 
            
            # On déplace la caisse
            self.grille[ny][nx] = ' ' if dest == '$' else '.' # L'ancienne place de la caisse
            self.grille[nny][nnx] = '*' if dest_caisse == '.' else '$' # La nouvelle place de la caisse

        # 3. On déplace le joueur
        case_actuelle = self.grille[y][x]
        self.grille[y][x] = ' ' if case_actuelle == '@' else '.'
        
        nouvelle_case = self.grille[ny][nx]
        self.grille[ny][nx] = '+' if nouvelle_case == '.' else '@'
        
        self.joueur_pos = [nx, ny] # On met à jour les coordonnées du joueur

    def est_victoire(self):
        """Vérifie s'il reste des caisses ($) qui ne sont pas sur des cibles (*)."""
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


# --- Création du niveau et lancement ---
niveau = """
#######
#     #
# .$. #
#  @  #
#     #
#######
"""

mon_jeu = JeuSokoban(niveau)
mon_jeu.jouer()
    
