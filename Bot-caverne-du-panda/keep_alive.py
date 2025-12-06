from flask import Flask
from threading import Thread
import logging

# Désactiver les logs Flask pour éviter le spam
log = logging.getLogger('werkzeug')
log.setLevel(logging.ERROR)

app = Flask('')

@app.route('/')
def home():
    return """
    <html>
        <head>
            <title>Bot Discord - En ligne</title>
            <meta http-equiv="refresh" content="300">
        </head>
        <body style="background: #2C2F33; color: white; font-family: Arial; text-align: center; padding-top: 100px;">
            <h1>🤖 Bot Discord est en ligne !</h1>
            <p>🟢 Statut : Actif</p>
            <p>🔄 Cette page se rafraîchit automatiquement toutes les 5 minutes</p>
        </body>
    </html>
    """

@app.route('/ping')
def ping():
    return "pong", 200

def _run():
    # Port 8080 compatible avec Replit
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    """Start the small Flask server in a background thread."""
    t = Thread(target=_run)
    t.daemon = True
    t.start()
    print("✅ Keep-alive server démarré sur le port 8080")
