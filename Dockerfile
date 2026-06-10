# ── Étape 1 : image de base légère ──────────────────────────────────────────
FROM python:3.11-slim

# Empêche Python d'écrire des .pyc et bufferise stdout/stderr
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Répertoire de travail dans le container
WORKDIR /app

# Copie d'abord les requirements pour profiter du cache Docker
# (si requirements.txt ne change pas, cette couche est mise en cache)
COPY app/requirements.txt .

# Installation des dépendances
RUN pip install --no-cache-dir -r requirements.txt

# Copie du code applicatif
COPY app/ .

# Expose le port Flask
EXPOSE 5000

# Utilisateur non-root pour la sécurité (bonne pratique DevSecOps)
RUN useradd -m appuser
USER appuser

# Commande de démarrage
CMD ["python", "main.py"]
