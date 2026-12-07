import tkinter as tk
# Création de la fenêtre
fenetre = tk.Tk()
fenetre.title("Calculatrice simple")
fenetre.geometry("300x300")
fenetre.configure(bg="#F0F0F0")

# Titre
titre = tk.Label(
fenetre,
text="Addition de deux nombres",
font=("Arial", 14, "bold"),
bg="#F0F0F0"

)
titre.pack(pady=15)

# Champs de saisie
nombre1 = tk.Entry(fenetre, font=("Arial", 12))
nombre1.pack(pady=5)
nombre2 = tk.Entry(fenetre, font=("Arial", 12))
nombre2.pack(pady=5)
# Résultat
resultat = tk.Label(
fenetre,
text="Résultat : ",
font=("Arial", 12),
bg="#F0F0F0"
)
resultat.pack(pady=10)
# Fonction d'addition
def additionner():
    a = float(nombre1.get())
    b = float(nombre2.get())

    somme = a + b

    resultat.config(text="Résultat : " + str(somme))

# Bouton
bouton = tk.Button(
fenetre,
text="Additionner",
command=additionner,
bg="#3498DB",
fg="white",
font=("Arial", 12)
)
bouton.pack(pady=10)

# Lancement
fenetre.mainloop()