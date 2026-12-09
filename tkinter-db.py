
import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

# CONNEXION A MYSQL
def obtenir_connexion():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="test"
    )


# AJOUTER UNE PERSONNE
def ajouter_personne():
    nom = entry_nom.get().strip()
    prenom = entry_prenom.get().strip()

    if nom == "" or prenom == "":
        messagebox.showwarning(
            "Attention",
            "Veuillez remplir le nom et le prénom."
        )
        return

    try:
        connexion = obtenir_connexion()
        curseur = connexion.cursor()

        sql = "INSERT INTO personnes (nom, prenom) VALUES (%s, %s)"
        valeurs = (nom, prenom)

        curseur.execute(sql, valeurs)
        connexion.commit()

        curseur.close()
        connexion.close()

        messagebox.showinfo(
            "Succès",
            "Personne ajoutée avec succès !"
        )

        entry_nom.delete(0, tk.END)
        entry_prenom.delete(0, tk.END)

        afficher_personnes()

    except mysql.connector.Error as erreur:
        messagebox.showerror("Erreur MySQL", str(erreur))


# AFFICHER LA LISTE DES PERSONNES
def afficher_personnes():
    try:
        connexion = obtenir_connexion()
        curseur = connexion.cursor()

        curseur.execute(
            "SELECT nom, prenom FROM personnes"
        )

        personnes = curseur.fetchall()

        # Effacer les anciennes lignes
        for ligne in tableau.get_children():
            tableau.delete(ligne)

        # Ajouter les données récupérées
        for personne in personnes:
            tableau.insert(
                "",
                tk.END,
                values=personne
            )

        curseur.close()
        connexion.close()

    except mysql.connector.Error as erreur:
        messagebox.showerror("Erreur MySQL", str(erreur))


# SUPPRIMER UNE PERSONNE
def supprimer_personne():
    selection = tableau.selection()

    if not selection:
        messagebox.showwarning(
            "Attention",
            "Veuillez sélectionner une personne."
        )
        return

    confirmation = messagebox.askyesno(
        "Confirmation",
        "Voulez-vous vraiment supprimer cette personne ?"
    )

    if not confirmation:
        return

    valeurs = tableau.item(selection[0], "values")
    identifiant = valeurs[0]

    try:
        connexion = obtenir_connexion()
        curseur = connexion.cursor()

        

        connexion.commit()

        curseur.close()
        connexion.close()

        messagebox.showinfo(
            "Succès",
            "Personne supprimée avec succès !"
        )

        afficher_personnes()

    except mysql.connector.Error as erreur:
        messagebox.showerror("Erreur MySQL", str(erreur))


# EFFACER LES CHAMPS
def effacer():
    entry_nom.delete(0, tk.END)
    entry_prenom.delete(0, tk.END)


# FENETRE PRINCIPALE
fenetre = tk.Tk()
fenetre.title("Gestion des personnes")
fenetre.geometry("750x600")
fenetre.configure(bg="#EAF2F8")
fenetre.resizable(False, False)


# TITRE
titre = tk.Label(
    fenetre,
    text="GESTION DES PERSONNES",
    font=("Arial", 20, "bold"),
    bg="#EAF2F8",
    fg="#154360"
)
titre.pack(pady=20)


# CADRE DE SAISIE
cadre = tk.Frame(
    fenetre,
    bg="white",
    padx=25,
    pady=20
)
cadre.pack(padx=30, fill="x")


# NOM
tk.Label(
    cadre,
    text="Nom :",
    font=("Arial", 12, "bold"),
    bg="white"
).grid(row=0, column=0, sticky="w", pady=10)

entry_nom = tk.Entry(
    cadre,
    font=("Arial", 12),
    width=35
)
entry_nom.grid(row=0, column=1, padx=15, pady=10)


# PRENOM
tk.Label(
    cadre,
    text="Prénom :",
    font=("Arial", 12, "bold"),
    bg="white"
).grid(row=1, column=0, sticky="w", pady=10)

entry_prenom = tk.Entry(
    cadre,
    font=("Arial", 12),
    width=35
)
entry_prenom.grid(row=1, column=1, padx=15, pady=10)


# CADRE DES BOUTONS
cadre_boutons = tk.Frame(
    cadre,
    bg="white"
)
cadre_boutons.grid(row=2, column=0, columnspan=2, pady=15)


# BOUTON AJOUTER
btn_ajouter = tk.Button(
    cadre_boutons,
    text="AJOUTER",
    command=ajouter_personne,
    bg="#27AE60",
    fg="white",
    font=("Arial", 10, "bold"),
    width=14
)
btn_ajouter.grid(row=0, column=0, padx=5)


# BOUTON AFFICHER
btn_afficher = tk.Button(
    cadre_boutons,
    text="AFFICHER",
    command=afficher_personnes,
    bg="#2980B9",
    fg="white",
    font=("Arial", 10, "bold"),
    width=14
)
btn_afficher.grid(row=0, column=1, padx=5)


# BOUTON SUPPRIMER
btn_supprimer = tk.Button(
    cadre_boutons,
    text="SUPPRIMER",
    command=supprimer_personne,
    bg="#C0392B",
    fg="white",
    font=("Arial", 10, "bold"),
    width=14
)
btn_supprimer.grid(row=0, column=2, padx=5)


# BOUTON EFFACER
btn_effacer = tk.Button(
    cadre_boutons,
    text="EFFACER",
    command=effacer,
    bg="#F39C12",
    fg="white",
    font=("Arial", 10, "bold"),
    width=14
)
btn_effacer.grid(row=0, column=3, padx=5)


# CADRE DU TABLEAU
cadre_tableau = tk.Frame(
    fenetre,
    bg="#EAF2F8"
)
cadre_tableau.pack(padx=30, pady=20, fill="both", expand=True)


# TITRE DU TABLEAU
tk.Label(
    cadre_tableau,
    text="LISTE DES PERSONNES ENREGISTREES",
    font=("Arial", 13, "bold"),
    bg="#EAF2F8",
    fg="#154360"
).pack(pady=10)


# TABLEAU TREEVIEW
tableau = ttk.Treeview(
    cadre_tableau,
    columns=( "nom", "prenom"),
    show="headings",
    height=12
)


tableau.heading("nom", text="NOM")
tableau.heading("prenom", text="PRENOM")

tableau.column("nom", width=250, anchor="center")
tableau.column("prenom", width=250, anchor="center")

tableau.pack(fill="both", expand=True)


# CHARGER LES DONNEES AU DEMARRAGE
try:
    afficher_personnes()
except Exception:
    pass


# LANCEMENT
fenetre.mainloop()
