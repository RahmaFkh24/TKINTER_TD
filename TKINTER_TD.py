
import tkinter as tk
from tkinter import messagebox
import cv2
from PIL import Image, ImageTk

camera = None
camera_active = False

# Activer la caméra
def activer_camera():
    global camera, camera_active

    if camera_active:
        return

    # Essayer d'ouvrir la caméra principale
    camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    # Si cela échoue, essayer la méthode standard
    if not camera.isOpened():
        camera.release()
        camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        camera.release()
        camera = None

        messagebox.showerror(
            "Erreur",
            "Impossible d'ouvrir la caméra.\n"
            "Vérifiez les paramètres de Windows."
        )
        return

    camera_active = True
    bouton_activer.config(state="disabled")
    bouton_arreter.config(state="normal")

    afficher_image()


# Afficher la caméra
def afficher_image():
    global camera, camera_active

    if not camera_active or camera is None:
        return

    ret, image = camera.read()

    if not ret:
        arreter_camera()

        messagebox.showerror(
            "Erreur",
            "La caméra est ouverte, mais aucune image n'est reçue."
        )
        return

    # Conversion BGR vers RGB
    image = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2RGB
    )

    # Image réduite
    image = cv2.resize(
        image,
        (400, 225)
    )

    # Conversion pour Tkinter
    image_pil = Image.fromarray(image)
    image_tk = ImageTk.PhotoImage(image_pil)

    # Afficher l'image
    label_camera.config(image=image_tk)
    label_camera.image = image_tk

    # Actualiser la caméra
    fenetre.after(30, afficher_image)


# Arrêter la caméra
def arreter_camera():
    global camera, camera_active

    camera_active = False

    if camera is not None:
        camera.release()
        camera = None

    label_camera.config(image="")
    label_camera.image = None

    bouton_activer.config(state="normal")
    bouton_arreter.config(state="disabled")


# Fermer l'application
def fermer_application():
    arreter_camera()
    fenetre.destroy()


# Création de la fenêtre
fenetre = tk.Tk()
fenetre.title("Webcam du PC")

# Interface compacte
fenetre.geometry("500x380")
fenetre.resizable(False, False)

# Nouvelle couleur de fond
fenetre.configure(bg="#F1F0FA")

# Titre
titre = tk.Label(
    fenetre,
    text="CAMERA DU PC",
    font=("Arial", 15, "bold"),
    bg="#F1F0FA",
    fg="#5B21B6"
)
titre.pack(pady=6)

# Zone caméra
label_camera = tk.Label(
    fenetre,
    bg="#1E293B"
)
label_camera.pack(pady=5)

# Cadre des boutons
cadre_boutons = tk.Frame(
    fenetre,
    bg="#F1F0FA"
)
cadre_boutons.pack(pady=8)

# Bouton Activer
bouton_activer = tk.Button(
    cadre_boutons,
    text="▶ ACTIVER",
    font=("Arial", 9, "bold"),
    bg="#6366F1",
    fg="white",
    activebackground="#4F46E5",
    activeforeground="white",
    width=15,
    command=activer_camera,
    relief="flat",
    cursor="hand2"
)
bouton_activer.pack(
    side="left",
    padx=6
)

# Bouton Arrêter
bouton_arreter = tk.Button(
    cadre_boutons,
    text="■ ARRETER",
    font=("Arial", 9, "bold"),
    bg="#F97316",
    fg="white",
    activebackground="#EA580C",
    activeforeground="white",
    width=15,
    state="disabled",
    command=arreter_camera,
    relief="flat",
    cursor="hand2"
)
bouton_arreter.pack(
    side="left",
    padx=6
)

# Fermer application
fenetre.protocol(
    "WM_DELETE_WINDOW",
    fermer_application
)

# Lancer l'application
fenetre.mainloop()
