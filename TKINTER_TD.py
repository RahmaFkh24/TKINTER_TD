
import tkinter as tk
from tkinter import messagebox
import smtplib
from email.message import EmailMessage

# Fonction d'envoi du mail
def envoyer_mail():
    expediteur = entry_expediteur.get().strip()
    mot_de_passe = entry_mdp.get()
    destinataire = entry_destinataire.get().strip()
    sujet = entry_sujet.get().strip()
    contenu = zone_message.get("1.0", tk.END).strip()

    # Vérification des champs
    if not expediteur or not mot_de_passe or not destinataire or not sujet or not contenu:
        messagebox.showwarning(
            "Attention",
            "Veuillez remplir tous les champs."
        )
        return

    try:
        # Création du message
        msg = EmailMessage()
        msg["From"] = expediteur
        msg["To"] = destinataire
        msg["Subject"] = sujet
        msg.set_content(contenu)

        # Connexion au serveur Gmail
        serveur = smtplib.SMTP("smtp.gmail.com", 587)
        serveur.starttls()
        serveur.login(expediteur, mot_de_passe)

        # Envoi du message
        serveur.send_message(msg)
        serveur.quit()

        messagebox.showinfo(
            "Succès",
            "Votre e-mail a été envoyé avec succès !"
        )

        # Effacer les champs après l'envoi
        entry_destinataire.delete(0, tk.END)
        entry_sujet.delete(0, tk.END)
        zone_message.delete("1.0", tk.END)

    except Exception as erreur:
        messagebox.showerror(
            "Erreur d'envoi",
            f"Impossible d'envoyer le mail :\n{erreur}"
        )


# Fonction pour effacer les champs
def effacer():
    entry_destinataire.delete(0, tk.END)
    entry_sujet.delete(0, tk.END)
    zone_message.delete("1.0", tk.END)


# Création de la fenêtre principale
fenetre = tk.Tk()
fenetre.title("Application d'envoi d'e-mails")
fenetre.geometry("650x650")
fenetre.configure(bg="#EAF2F8")
fenetre.resizable(False, False)

# Titre
titre = tk.Label(
    fenetre,
    text="APPLICATION D'ENVOI D'E-MAILS",
    font=("Arial", 18, "bold"),
    bg="#EAF2F8",
    fg="#154360"
)
titre.pack(pady=20)

# Cadre principal
cadre = tk.Frame(fenetre, bg="white", padx=25, pady=20)
cadre.pack(padx=25, fill="both", expand=True)

# Adresse de l'expéditeur
tk.Label(
    cadre,
    text="Votre adresse Gmail :",
    font=("Arial", 11, "bold"),
    bg="white"
).pack(anchor="w")

entry_expediteur = tk.Entry(cadre, font=("Arial", 11), width=55)
entry_expediteur.pack(pady=7)

# Mot de passe
tk.Label(
    cadre,
    text="Mot de passe d'application Gmail :",
    font=("Arial", 11, "bold"),
    bg="white"
).pack(anchor="w")

entry_mdp = tk.Entry(
    cadre,
    font=("Arial", 11),
    width=55,
    show="*"
)
entry_mdp.pack(pady=7)

# Destinataire
tk.Label(
    cadre,
    text="Adresse du destinataire :",
    font=("Arial", 11, "bold"),
    bg="white"
).pack(anchor="w")

entry_destinataire = tk.Entry(cadre, font=("Arial", 11), width=55)
entry_destinataire.pack(pady=7)

# Sujet
tk.Label(
    cadre,
    text="Objet du message :",
    font=("Arial", 11, "bold"),
    bg="white"
).pack(anchor="w")

entry_sujet = tk.Entry(cadre, font=("Arial", 11), width=55)
entry_sujet.pack(pady=7)

# Contenu du message
tk.Label(
    cadre,
    text="Votre message :",
    font=("Arial", 11, "bold"),
    bg="white"
).pack(anchor="w")

zone_message = tk.Text(
    cadre,
    font=("Arial", 11),
    width=55,
    height=10,
    wrap="word"
)
zone_message.pack(pady=10)

# Boutons
cadre_boutons = tk.Frame(cadre, bg="white")
cadre_boutons.pack(pady=15)

bouton_envoyer = tk.Button(
    cadre_boutons,
    text="ENVOYER",
    font=("Arial", 11, "bold"),
    bg="#2471A3",
    fg="white",
    width=15,
    command=envoyer_mail
)
bouton_envoyer.pack(side="left", padx=10)

bouton_effacer = tk.Button(
    cadre_boutons,
    text="EFFACER",
    font=("Arial", 11, "bold"),
    bg="#CB4335",
    fg="white",
    width=15,
    command=effacer
)
bouton_effacer.pack(side="left", padx=10)

# Lancement de l'application
fenetre.mainloop()
