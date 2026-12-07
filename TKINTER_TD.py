import tkinter as tk
compteur = 0
def compter():
    global compteur
    compteur += 1
    label.config(text="Nombre de clics : " + str(compteur))
fenetre = tk.Tk()
fenetre.title("Compteur")
fenetre.geometry("300x200")
label = tk.Label(fenetre, text="Nombre de clics : 0")

label.pack(pady=20)
bouton = tk.Button(fenetre, text="Cliquez ici", command=compter)
bouton.pack()
fenetre.mainloop()