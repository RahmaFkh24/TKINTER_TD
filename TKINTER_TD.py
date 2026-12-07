import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

# Création de la fenêtre principale
fenetre = tk.Tk()
fenetre.title("Application Tkinter")
fenetre.geometry("700x500")
fenetre.configure(bg="#EAF2F8")
# Fonction pour afficher l'image
def afficher_image():
    try:
        # Chargement de l'image PNG
        image = Image.open("image.png")
        # Redimensionnement de l'image
        image = image.resize((400, 300))
        # Conversion pour Tkinter
        image_tk = ImageTk.PhotoImage(image)
        # Affichage dans le Label
        label_image.config(image=image_tk, text="")
        label_image.image = image_tk
    except FileNotFoundError:
        messagebox.showerror(
        "Erreur",
        "Le fichier image.png est introuvable !"
        )

# Titre
titre = tk.Label(
fenetre,

text="Mon application Tkinter",
font=("Arial", 20, "bold"),
bg="#EAF2F8",
fg="#154360"
)
titre.pack(pady=20)

# Bouton
bouton = tk.Button(
fenetre,
text="Afficher l'image",
command=afficher_image,
font=("Arial", 14, "bold"),
bg="#2980B9",
fg="white",
padx=20,
pady=10
)
bouton.pack(pady=15)
# Zone d'affichage de l'image
label_image = tk.Label(
fenetre,
bg="#EAF2F8"
)
label_image.pack(pady=10)
# Lancement de l'application
fenetre.mainloop()