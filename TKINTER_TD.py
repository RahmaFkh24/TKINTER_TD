import smtplib
import ssl
import threading
import tkinter as tk
from email.message import EmailMessage
from tkinter import filedialog, messagebox, ttk

import cv2
from PIL import Image, ImageTk


camera = None
camera_active = False
video = None
video_playing = False
video_after_id = None
video_photo = None
image_photo = None


def afficher_image_camera():
    global camera, camera_active

    if not camera_active or camera is None:
        return

    ret, frame = camera.read()
    if not ret:
        arreter_camera()
        messagebox.showerror("Erreur", "La caméra ne transmet aucune image.")
        return

    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    frame = cv2.resize(frame, (640, 360))
    photo = ImageTk.PhotoImage(Image.fromarray(frame))
    label_camera.config(image=photo, text="")
    label_camera.image = photo
    fenetre.after(30, afficher_image_camera)


def activer_camera():
    global camera, camera_active

    if camera_active:
        return

    camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    if not camera.isOpened():
        camera.release()
        camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        camera.release()
        camera = None
        messagebox.showerror(
            "Erreur",
            "Impossible d'ouvrir la caméra. Vérifiez les paramètres de Windows.",
        )
        return

    camera_active = True
    bouton_activer.config(state="disabled")
    bouton_arreter.config(state="normal")
    afficher_image_camera()


def arreter_camera():
    global camera, camera_active

    camera_active = False
    if camera is not None:
        camera.release()
        camera = None

    label_camera.config(image="", text="Caméra arrêtée")
    label_camera.image = None
    bouton_activer.config(state="normal")
    bouton_arreter.config(state="disabled")


def ouvrir_image():
    global image_photo

    chemin = filedialog.askopenfilename(
        title="Choisir une image",
        filetypes=[
            ("Images", "*.png *.jpg *.jpeg *.bmp *.gif"),
            ("Tous les fichiers", "*.*"),
        ],
    )
    if not chemin:
        return

    try:
        image = Image.open(chemin)
        image.thumbnail((680, 440))
        image_photo = ImageTk.PhotoImage(image)
        label_image.config(image=image_photo, text="")
        label_image.image = image_photo
    except (OSError, tk.TclError) as erreur:
        messagebox.showerror("Erreur", "Impossible d'ouvrir l'image : " + str(erreur))


def arreter_video():
    global video, video_playing, video_after_id, video_photo

    video_playing = False
    if video_after_id is not None:
        fenetre.after_cancel(video_after_id)
        video_after_id = None
    if video is not None:
        video.release()
        video = None

    video_photo = None
    label_video.config(image="", text="Aucune vidéo ouverte")
    label_video.image = None
    bouton_pause.config(text="⏸ Pause", state="disabled")
    bouton_arret_video.config(state="disabled")


def ouvrir_video():
    global video

    chemin = filedialog.askopenfilename(
        title="Choisir une vidéo",
        filetypes=[
            ("Vidéos", "*.mp4 *.avi *.mov *.mkv"),
            ("Tous les fichiers", "*.*"),
        ],
    )
    if not chemin:
        return

    arreter_video()
    video = cv2.VideoCapture(chemin)
    if not video.isOpened():
        video.release()
        video = None
        messagebox.showerror("Erreur", "Impossible d'ouvrir cette vidéo.")
        return

    bouton_pause.config(text="⏸ Pause", state="normal")
    bouton_arret_video.config(state="normal")
    reprendre_video()


def reprendre_video():
    global video_playing

    if video is None or video_playing:
        return

    video_playing = True
    bouton_pause.config(text="⏸ Pause")
    afficher_image_video()


def basculer_pause_video():
    global video_playing

    if video_playing:
        video_playing = False
        bouton_pause.config(text="▶ Reprendre")
    else:
        reprendre_video()


def afficher_image_video():
    global video_after_id, video_photo

    if not video_playing or video is None:
        return

    ret, frame = video.read()
    if not ret:
        arreter_video()
        return

    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    frame = cv2.resize(frame, (640, 360))
    video_photo = ImageTk.PhotoImage(Image.fromarray(frame))
    label_video.config(image=video_photo, text="")
    label_video.image = video_photo
    video_after_id = fenetre.after(30, afficher_image_video)


def envoyer_email():
    serveur = champ_serveur.get().strip()
    port_texte = champ_port.get().strip()
    expediteur = champ_expediteur.get().strip()
    mot_de_passe = champ_mot_de_passe.get()
    destinataire = champ_destinataire.get().strip()
    sujet = champ_sujet.get().strip()
    contenu = champ_message.get("1.0", "end").strip()

    if not all((serveur, port_texte, expediteur, mot_de_passe, destinataire, sujet)):
        messagebox.showwarning(
            "Champs manquants",
            "Renseignez le serveur, le port, l'expéditeur, le mot de passe, "
            "le destinataire et le sujet.",
        )
        return

    try:
        port = int(port_texte)
        if not 1 <= port <= 65535:
            raise ValueError
    except ValueError:
        messagebox.showerror("Port invalide", "Le port doit être compris entre 1 et 65535.")
        return

    message = EmailMessage()
    message["From"] = expediteur
    message["To"] = destinataire
    message["Subject"] = sujet
    message.set_content(contenu)
    utiliser_ssl = ssl_var.get()
    bouton_envoyer.config(state="disabled")
    statut_mail.config(text="Envoi en cours...")

    def envoyer():
        try:
            if utiliser_ssl:
                with smtplib.SMTP_SSL(
                    serveur, port, context=ssl.create_default_context(), timeout=20
                ) as connexion:
                    connexion.login(expediteur, mot_de_passe)
                    connexion.send_message(message)
            else:
                with smtplib.SMTP(serveur, port, timeout=20) as connexion:
                    connexion.ehlo()
                    connexion.starttls(context=ssl.create_default_context())
                    connexion.ehlo()
                    connexion.login(expediteur, mot_de_passe)
                    connexion.send_message(message)
            fenetre.after(0, terminer_envoi, None)
        except (OSError, smtplib.SMTPException) as erreur:
            fenetre.after(0, terminer_envoi, str(erreur))

    threading.Thread(target=envoyer, daemon=True).start()


def terminer_envoi(erreur):
    bouton_envoyer.config(state="normal")
    if erreur is None:
        statut_mail.config(text="E-mail envoyé.")
        messagebox.showinfo("E-mail", "L'e-mail a été envoyé.")
    else:
        statut_mail.config(text="Échec de l'envoi.")
        messagebox.showerror("Erreur d'envoi", erreur)


def fermer_application():
    arreter_camera()
    arreter_video()
    fenetre.destroy()


fenetre = tk.Tk()
fenetre.title("E-mail, images, vidéos et caméra")
fenetre.geometry("820x620")
fenetre.minsize(720, 540)
fenetre.configure(bg="#F1F0FA")

style = ttk.Style(fenetre)
style.configure("TNotebook", background="#F1F0FA")
style.configure("TNotebook.Tab", padding=(18, 8), font=("Arial", 10, "bold"))

notebook = ttk.Notebook(fenetre)
notebook.pack(fill="both", expand=True, padx=14, pady=14)

onglet_mail = tk.Frame(notebook, bg="#F1F0FA")
onglet_image = tk.Frame(notebook, bg="#F1F0FA")
onglet_video = tk.Frame(notebook, bg="#F1F0FA")
onglet_camera = tk.Frame(notebook, bg="#F1F0FA")
notebook.add(onglet_mail, text="E-mail")
notebook.add(onglet_image, text="Image")
notebook.add(onglet_video, text="Vidéo")
notebook.add(onglet_camera, text="Caméra")

tk.Label(
    onglet_mail, text="ENVOYER UN E-MAIL", font=("Arial", 16, "bold"),
    bg="#F1F0FA", fg="#5B21B6",
).pack(pady=(18, 10))

formulaire_mail = tk.Frame(onglet_mail, bg="#F1F0FA")
formulaire_mail.pack(fill="x", padx=35)

def ajouter_champ(parent, ligne, libelle, valeur="", masque=None):
    tk.Label(parent, text=libelle, bg="#F1F0FA", anchor="w").grid(
        row=ligne, column=0, sticky="w", padx=(0, 12), pady=5
    )
    champ = tk.Entry(parent, show=masque)
    champ.insert(0, valeur)
    champ.grid(row=ligne, column=1, sticky="ew", pady=5)
    return champ


formulaire_mail.columnconfigure(1, weight=1)
champ_serveur = ajouter_champ(formulaire_mail, 0, "Serveur SMTP", "smtp.gmail.com")
champ_port = ajouter_champ(formulaire_mail, 1, "Port", "587")
champ_expediteur = ajouter_champ(formulaire_mail, 2, "Votre adresse e-mail")
champ_mot_de_passe = ajouter_champ(
    formulaire_mail, 3, "Mot de passe / mot de passe d'application", masque="*"
)
champ_destinataire = ajouter_champ(formulaire_mail, 4, "Destinataire")
champ_sujet = ajouter_champ(formulaire_mail, 5, "Sujet")

tk.Label(formulaire_mail, text="Message", bg="#F1F0FA", anchor="nw").grid(
    row=6, column=0, sticky="nw", padx=(0, 12), pady=5
)
champ_message = tk.Text(formulaire_mail, height=7, wrap="word")
champ_message.grid(row=6, column=1, sticky="ew", pady=5)

ssl_var = tk.BooleanVar(value=False)
tk.Checkbutton(
    formulaire_mail, text="Utiliser SSL (souvent port 465)",
    variable=ssl_var, bg="#F1F0FA",
).grid(row=7, column=1, sticky="w", pady=5)

bouton_envoyer = tk.Button(
    formulaire_mail, text="Envoyer", command=envoyer_email,
    bg="#6366F1", fg="white", activebackground="#4F46E5",
    font=("Arial", 10, "bold"), relief="flat", cursor="hand2",
)
bouton_envoyer.grid(row=8, column=1, sticky="e", pady=8)
statut_mail = tk.Label(formulaire_mail, text="", bg="#F1F0FA", fg="#475569")
statut_mail.grid(row=9, column=1, sticky="w")
tk.Label(
    formulaire_mail,
    text="Pour Gmail, utilisez un mot de passe d'application. Les identifiants ne sont pas enregistrés.",
    bg="#F1F0FA", fg="#475569", wraplength=600, justify="left",
).grid(row=10, column=1, sticky="w", pady=8)

tk.Label(
    onglet_image, text="VISIONNEUSE D'IMAGES", font=("Arial", 16, "bold"),
    bg="#F1F0FA", fg="#5B21B6",
).pack(pady=18)
tk.Button(
    onglet_image, text="Ouvrir une image", command=ouvrir_image,
    bg="#6366F1", fg="white", relief="flat", cursor="hand2",
).pack(pady=8)
label_image = tk.Label(onglet_image, text="Aucune image ouverte", bg="#1E293B", fg="white")
label_image.pack(fill="both", expand=True, padx=20, pady=12)

tk.Label(
    onglet_video, text="LECTEUR VIDÉO", font=("Arial", 16, "bold"),
    bg="#F1F0FA", fg="#5B21B6",
).pack(pady=18)
label_video = tk.Label(onglet_video, text="Aucune vidéo ouverte", bg="#1E293B", fg="white")
label_video.pack(padx=20, pady=12)
cadre_video = tk.Frame(onglet_video, bg="#F1F0FA")
cadre_video.pack(pady=8)
tk.Button(
    cadre_video, text="Ouvrir une vidéo", command=ouvrir_video,
    bg="#6366F1", fg="white", relief="flat", cursor="hand2",
).pack(side="left", padx=6)
bouton_pause = tk.Button(
    cadre_video, text="⏸ Pause", command=basculer_pause_video,
    state="disabled", relief="flat", cursor="hand2",
)
bouton_pause.pack(side="left", padx=6)
bouton_arret_video = tk.Button(
    cadre_video, text="■ Arrêter", command=arreter_video,
    state="disabled", relief="flat", cursor="hand2",
)
bouton_arret_video.pack(side="left", padx=6)

tk.Label(
    onglet_camera, text="CAMÉRA DU PC", font=("Arial", 16, "bold"),
    bg="#F1F0FA", fg="#5B21B6",
).pack(pady=18)
label_camera = tk.Label(onglet_camera, text="Caméra arrêtée", bg="#1E293B", fg="white")
label_camera.pack(pady=8)
cadre_camera = tk.Frame(onglet_camera, bg="#F1F0FA")
cadre_camera.pack(pady=8)
bouton_activer = tk.Button(
    cadre_camera, text="▶ Activer", command=activer_camera,
    bg="#6366F1", fg="white", relief="flat", cursor="hand2",
)
bouton_activer.pack(side="left", padx=6)
bouton_arreter = tk.Button(
    cadre_camera, text="■ Arrêter", command=arreter_camera,
    state="disabled", bg="#F97316", fg="white", relief="flat", cursor="hand2",
)
bouton_arreter.pack(side="left", padx=6)

fenetre.protocol("WM_DELETE_WINDOW", fermer_application)
fenetre.mainloop()
