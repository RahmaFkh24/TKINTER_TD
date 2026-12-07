import smtplib
import ssl
import socket
EMAIL = "rahma.fakhfakh@ipsas.tn"
MOT_DE_PASSE = ""
try:
    print("1. Test de connexion au serveur Gmail...")
    contexte = ssl.create_default_context()
    serveur = smtplib.SMTP_SSL(
    "smtp.gmail.com",
    465,
    timeout=30,
    context=contexte
    )
    print("2. Connexion SMTP réussie.")

    serveur.ehlo()
    print("3. Serveur Gmail reconnu.")
    print("4. Test d'authentification...")

    serveur.login(
    EMAIL,
    MOT_DE_PASSE.replace(" ", "")
    )
    print("5. Authentification réussie !")
    serveur.quit()
    print("TEST TERMINE AVEC SUCCES")

except socket.timeout:
    print("ERREUR : délai de connexion dépassé.")

except socket.gaierror as e:
    print("ERREUR DNS :", e)
except smtplib.SMTPAuthenticationError as e:
    print("ERREUR AUTHENTIFICATION :", e)
except smtplib.SMTPServerDisconnected as e:
    print("ERREUR : serveur Gmail déconnecté :", e)
except Exception as e:
    print("AUTRE ERREUR :", type(e).__name__, e)