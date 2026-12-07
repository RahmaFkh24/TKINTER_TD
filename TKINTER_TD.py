import tkinter as tk
from tkinter import filedialog, messagebox

# Création de la fenêtre principale
fenetre = tk.Tk()

fenetre.title("Application d'importation vidéo")
fenetre.geometry("700x400")
fenetre.configure(bg="#EAF2F8")
# Variable pour stocker le chemin de la vidéo
chemin_video = ""
# Fonction d'importation vidéo
def importer_video():
    global chemin_video
    chemin_video = filedialog.askopenfilename(
        title="Sélectionner une vidéo",
        filetypes=[
            ("Fichiers vidéo", "*.mp4 *.avi *.mov *.mkv"),
            ("Tous les fichiers", "*.*")
        ]
    )
    if chemin_video:
        label_video.config(
            text="Vidéo sélectionnée :\n" + chemin_video,
            fg="green"
        )
    else:
        label_video.config(
            text="Aucune vidéo sélectionnée",
            fg="red"
        )
# Titre
titre = tk.Label(
fenetre,
text="Importation d'une vidéo",
font=("Arial", 20, "bold"),
bg="#EAF2F8",
fg="#154360"
)
titre.pack(pady=30)
# Bouton d'importation
bouton = tk.Button(

fenetre,
text="Importer une vidéo",
command=importer_video,
font=("Arial", 14, "bold"),
bg="#2980B9",
fg="white",
padx=20,
pady=10
)
bouton.pack(pady=20)
# Zone d'affichage du chemin
label_video = tk.Label(
fenetre,
text="Aucune vidéo sélectionnée",
font=("Arial", 11),
bg="#EAF2F8",
fg="red",
wraplength=600
)
label_video.pack(pady=20)
# Lancement de l'application
fenetre.mainloop()