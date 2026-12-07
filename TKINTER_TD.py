import tkinter as tk
import random
# Création de la fenêtre
fenetre = tk.Tk()
fenetre.title("Changer la couleur")
fenetre.geometry("300x250")
fenetre.configure(bg="white")
# Titre
titre = tk.Label(
fenetre,
text="Générateur de couleurs",
font=("Arial", 14, "bold"),
bg="white"
)
titre.pack(pady=20)
# Fonction pour changer la couleur
def changer_couleur():
    couleurs = ["red", "blue", "green", "yellow","pink", "orange", "purple", "cyan"]
    couleur = random.choice(couleurs)
    fenetre.configure(bg=couleur)
    titre.configure(bg=couleur)
# Bouton
bouton = tk.Button(
fenetre,
text="Changer la couleur",
command=changer_couleur,
font=("Arial", 12),

bg="#34495E",
fg="white"
)
bouton.pack(pady=20)
# Lancement de l'application
fenetre.mainloop()