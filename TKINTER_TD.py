
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import cv2
import os

# Variables
cap = None
lecture = False
after_id = None
image_tk = None

# FENETRE PRINCIPALE
fenetre = tk.Tk()
fenetre.title("Lecteur vidéo")
fenetre.geometry("900x650")
fenetre.configure(bg="#EAF2F8")
fenetre.resizable(True, True)

# TITRE
titre = tk.Label(
    fenetre,
    text="LECTEUR VIDEO",
    font=("Arial", 22, "bold"),
    bg="#EAF2F8",
    fg="#154360"
)
titre.pack(pady=15)

# ZONE VIDEO
cadre_video = tk.Frame(
    fenetre,
    bg="black",
    width=640,
    height=360
)
cadre_video.pack(pady=10)
cadre_video.pack_propagate(False)

zone_video = tk.Label(cadre_video, bg="black")
zone_video.pack(expand=True)

# INFORMATIONS
label_info = tk.Label(
    fenetre,
    text="Aucune vidéo importée",
    font=("Arial", 12),
    bg="#EAF2F8",
    fg="red"
)
label_info.pack(pady=10)

# AFFICHER UNE IMAGE
def afficher_frame(frame):
    global image_tk

    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    hauteur, largeur = frame.shape[:2]
    ratio = min(640 / largeur, 360 / hauteur)

    frame = cv2.resize(
        frame,
        (int(largeur * ratio), int(hauteur * ratio))
    )

    image = Image.fromarray(frame)
    image_tk = ImageTk.PhotoImage(image)

    zone_video.config(image=image_tk)


# PAUSE
def pause_video():
    global lecture, after_id

    lecture = False

    if after_id is not None:
        fenetre.after_cancel(after_id)
        after_id = None


# ARRET
def arreter():
    global lecture, after_id, cap

    pause_video()

    if cap is not None and cap.isOpened():
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)

        retour, frame = cap.read()

        if retour:
            afficher_frame(frame)


# IMPORTER VIDEO
def importer_video():
    global cap

    arreter()

    fichier = filedialog.askopenfilename(
        title="Choisir une vidéo",
        filetypes=[
            ("Vidéos", "*.mp4 *.avi *.mov *.mkv")
        ]
    )

    if not fichier:
        return

    if cap is not None:
        cap.release()

    cap = cv2.VideoCapture(fichier)

    if not cap.isOpened():
        messagebox.showerror(
            "Erreur",
            "Impossible d'ouvrir la vidéo"
        )
        cap.release()
        cap = None
        return

    label_info.config(
        text="Vidéo : " + os.path.basename(fichier),
        fg="green"
    )

    retour, frame = cap.read()

    if retour:
        afficher_frame(frame)
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)


# LECTURE
def lire_video():
    global lecture

    if cap is None:
        messagebox.showwarning(
            "Attention",
            "Importez une vidéo !"
        )
        return

    if not lecture:
        lecture = True
        lire_frame()


def lire_frame():
    global lecture, after_id

    if not lecture or cap is None:
        return

    retour, frame = cap.read()

    if retour:
        afficher_frame(frame)

        fps = cap.get(cv2.CAP_PROP_FPS)

        if fps <= 0 or fps > 120:
            fps = 25

        after_id = fenetre.after(
            int(1000 / fps),
            lire_frame
        )

    else:
        lecture = False
        after_id = None
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)


# CADRE DES BOUTONS
cadre_boutons = tk.Frame(
    fenetre,
    bg="#EAF2F8"
)
cadre_boutons.pack(pady=20)

# BOUTON IMPORTER
btn_importer = tk.Button(
    cadre_boutons,
    text="IMPORTER VIDEO",
    command=importer_video,
    bg="#2980B9",
    fg="white",
    font=("Arial", 11, "bold"),
    width=16,
    height=2
)
btn_importer.grid(row=0, column=0, padx=8)

# BOUTON LIRE
btn_lire = tk.Button(
    cadre_boutons,
    text="LIRE",
    command=lire_video,
    bg="#27AE60",
    fg="white",
    font=("Arial", 11, "bold"),
    width=12,
    height=2
)
btn_lire.grid(row=0, column=1, padx=8)

# BOUTON PAUSE
btn_pause = tk.Button(
    cadre_boutons,
    text="PAUSE",
    command=pause_video,
    bg="#F39C12",
    fg="white",
    font=("Arial", 11, "bold"),
    width=12,
    height=2
)
btn_pause.grid(row=0, column=2, padx=8)

# BOUTON ARRETER
btn_stop = tk.Button(
    cadre_boutons,
    text="ARRETER",
    command=arreter,
    bg="#C0392B",
    fg="white",
    font=("Arial", 11, "bold"),
    width=12,
    height=2
)
btn_stop.grid(row=0, column=3, padx=8)


# FERMER APPLICATION
def fermer():
    global lecture, after_id, cap

    lecture = False

    if after_id is not None:
        fenetre.after_cancel(after_id)
        after_id = None

    if cap is not None:
        cap.release()
        cap = None

    fenetre.destroy()


fenetre.protocol("WM_DELETE_WINDOW", fermer)

# LANCEMENT
fenetre.mainloop()
