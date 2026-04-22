# -*- coding: utf-8 -*-
"""
Created on Wed Apr 22 16:34:30 2026

@author: bapti
"""

import tkinter as tk
from main import Terrain  # On importe votre classe depuis l'autre fichier !

# --- Configuration visuelle ---
TAILLE_CASE = 50  # Taille en pixels de chaque carré de la grille
COULEUR_MUR = "#555555"
COULEUR_FOND = "#DDDDDD"
COULEUR_CIBLE = "#FF5555"
COULEUR_BOITE = "#8B4513"       # Marron
COULEUR_BOITE_PLAGEE = "#32CD32" # Vert si bien placée
COULEUR_JOUEUR = "#1E90FF"      # Bleu

class FenetreSokoban:
    def __init__(self, matrice_niveau):
        # 1. On initialise votre moteur de jeu
        self.terrain = Terrain(matrice_niveau)
        
        # 2. On crée la fenêtre principale
        self.fenetre = tk.Tk()
        self.fenetre.title("Mon Premier Sokoban Graphique")
        self.fenetre.resizable(False, False) # Empêche de redimensionner

        # 3. On calcule la taille de la zone de dessin (Canvas)
        largeur_pixels = self.terrain.largeur * TAILLE_CASE
        hauteur_pixels = self.terrain.hauteur * TAILLE_CASE
        
        self.canvas = tk.Canvas(self.fenetre, width=largeur_pixels, height=hauteur_pixels, bg=COULEUR_FOND)
        self.canvas.pack()

        # 4. On connecte le clavier à notre fonction de déplacement
        self.fenetre.bind("<Key>", self.gerer_clavier)

        # 5. On dessine la grille une première fois et on lance la fenêtre
        self.dessiner()
        self.fenetre.mainloop()

    def dessiner(self):
        """Lit les données du 'Terrain' et dessine les formes correspondantes."""
        self.canvas.delete("all") # On efface l'écran précédent

        # Dessiner le fond (murs et cibles)
        for y in range(self.terrain.hauteur):
            for x in range(self.terrain.largeur):
                x_pixel = x * TAILLE_CASE
                y_pixel = y * TAILLE_CASE
                
                if (x, y) in self.terrain.murs:
                    self.canvas.create_rectangle(x_pixel, y_pixel, x_pixel + TAILLE_CASE, y_pixel + TAILLE_CASE, fill=COULEUR_MUR, outline="black")
                elif (x, y) in self.terrain.cibles:
                    # Un petit rond rouge au centre de la case pour la cible
                    self.canvas.create_oval(x_pixel + 15, y_pixel + 15, x_pixel + TAILLE_CASE - 15, y_pixel + TAILLE_CASE - 15, fill=COULEUR_CIBLE, outline="")

        # Dessiner les boîtes
        for boite in self.terrain.boites:
            x_pixel = boite.x * TAILLE_CASE
            y_pixel = boite.y * TAILLE_CASE
            # La boîte devient verte si elle est sur une cible
            couleur = COULEUR_BOITE_PLAGEE if (boite.x, boite.y) in self.terrain.cibles else COULEUR_BOITE
            # On dessine la boîte un peu plus petite que la case (marge de 5 pixels)
            self.canvas.create_rectangle(x_pixel + 5, y_pixel + 5, x_pixel + TAILLE_CASE - 5, y_pixel + TAILLE_CASE - 5, fill=couleur, outline="black")

        # Dessiner le joueur (un rond bleu)
        px = self.terrain.joueur.x * TAILLE_CASE
        py = self.terrain.joueur.y * TAILLE_CASE
        self.canvas.create_oval(px + 5, py + 5, px + TAILLE_CASE - 5, py + TAILLE_CASE - 5, fill=COULEUR_JOUEUR, outline="black")

    def gerer_clavier(self, event):
        """Récupère la touche pressée et appelle votre fonction tenter_deplacement."""
        touche = event.keysym # Récupère le nom de la touche
        
        if touche in ["Up", "z", "Z"]:
            self.terrain.tenter_deplacement(0, -1)
        elif touche in ["Down", "s", "S"]:
            self.terrain.tenter_deplacement(0, 1)
        elif touche in ["Left", "q", "Q"]:
            self.terrain.tenter_deplacement(-1, 0)
        elif touche in ["Right", "d", "D"]:
            self.terrain.tenter_deplacement(1, 0)

        # Après avoir calculé le mouvement, on redessine l'écran
        self.dessiner()

        # On vérifie la victoire
        if self.terrain.est_victoire():
            self.canvas.create_text(
                (self.terrain.largeur * TAILLE_CASE) / 2, 
                (self.terrain.hauteur * TAILLE_CASE) / 2, 
                text="VICTOIRE !", font=("Arial", 36, "bold"), fill="gold"
            )
            # On désactive le clavier pour figer le jeu
            self.fenetre.unbind("<Key>")


# ==========================================
# LANCEMENT DU JEU GRAPHIQUE
# ==========================================
niveau_matrice = [
    ['#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#'],
    ['#', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', '#'],
    ['#', ' ', '#', '#', '#', '#', ' ', ' ', '#', '#', '#', '#', '#', '#', ' ', '#'],
    ['#', ' ', '#', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', '#', ' ', '#'],
    ['#', ' ', '#', ' ', '.', '.', '.', ' ', '$', '$', '$', ' ', ' ', '#', ' ', '#'],
    ['#', ' ', ' ', ' ', '.', ' ', '.', ' ', '$', '@', '$', ' ', ' ', ' ', ' ', '#'],
    ['#', ' ', '#', ' ', '.', '.', '.', ' ', '$', '$', '$', ' ', ' ', '#', ' ', '#'],
    ['#', ' ', '#', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', '#', ' ', '#'],
    ['#', ' ', '#', '#', '#', '#', ' ', ' ', '#', '#', '#', '#', '#', '#', ' ', '#'],
    ['#', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', '#'],
    ['#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#']
]

# Il suffit de lancer ce fichier !
jeu = FenetreSokoban(niveau_matrice)