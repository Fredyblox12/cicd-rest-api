# CI/CD — Déploiement automatisé d'une API REST

![CI/CD Pipeline](https://github.com/TON_USERNAME/cicd-rest-api/actions/workflows/ci-cd.yml/badge.svg)
[![Quality Gate Status](https://sonarcloud.io/api/project_badges/measure?project=TON_USERNAME_cicd-rest-api&metric=alert_status)](https://sonarcloud.io/summary/new_code?id=TON_USERNAME_cicd-rest-api)
[![Coverage](https://sonarcloud.io/api/project_badges/measure?project=TON_USERNAME_cicd-rest-api&metric=coverage)](https://sonarcloud.io/summary/new_code?id=TON_USERNAME_cicd-rest-api)

Projet personnel démontrant la mise en place d'un pipeline CI/CD complet pour une API REST Flask,
avec analyse de qualité de code SonarCloud, containerisation Docker et déploiement automatisé
sur serveur Linux avec rollback automatique.

---

## Architecture du pipeline

```
Push GitHub
    │
    ▼
┌─────────┐    ┌─────────┐    ┌────────────┐    ┌──────────────┐    ┌──────────────────┐
│  Lint   │───▶│  Tests  │───▶│ SonarCloud │───▶│ Docker Build │───▶│ Deploy SSH       │
│ flake8  │    │ pytest  │    │  analyse   │    │   + Push     │    │ + Health Check   │
│         │    │coverage │    │  qualité   │    │  DockerHub   │    │ + Rollback auto  │
└─────────┘    └─────────┘    └────────────┘    └──────────────┘    └──────────────────┘
```

Chaque étape doit réussir pour passer à la suivante.
En cas d'échec du health check après déploiement → rollback automatique vers l'image précédente.

---

## Stack technique

| Outil | Rôle |
|---|---|
| Python 3.11 / Flask | API REST |
| pytest + pytest-cov | Tests unitaires et couverture |
| flake8 | Linting (qualité syntaxique) |
| Docker | Containerisation |
| Docker Hub | Registry d'images |
| GitHub Actions | Orchestration CI/CD |
| SonarCloud | Analyse qualité et sécurité du code |

---

## Structure du projet

```
cicd-rest-api/
├── .github/
│   └── workflows/
│       └── ci-cd.yml        ← Pipeline complet
├── app/
│   ├── main.py              ← API Flask (endpoints /health, /users)
│   ├── requirements.txt
│   └── tests/
│       └── test_api.py      ← 6 tests pytest
├── Dockerfile               ← Image Python slim, utilisateur non-root
├── sonar-project.properties ← Configuration SonarCloud
├── .gitignore
└── README.md
```

---

## Lancer le projet en local

**Prérequis :** Python 3.11+, Docker

```bash
# Cloner le repo
git clone https://github.com/TON_USERNAME/cicd-rest-api.git
cd cicd-rest-api

# Installer les dépendances
pip install -r app/requirements.txt

# Lancer les tests
pytest app/tests/ --cov=app -v

# Lancer avec Docker
docker build -t cicd-rest-api .
docker run -p 5000:5000 cicd-rest-api

# Tester l'API
curl http://localhost:5000/health
curl http://localhost:5000/users
```

---

## Configuration des secrets GitHub

Pour que le pipeline fonctionne, ajouter ces secrets dans
Settings → Secrets and variables → Actions :

| Secret | Valeur |
|---|---|
| `DOCKERHUB_USERNAME` | Ton pseudo Docker Hub |
| `DOCKERHUB_TOKEN` | Token Docker Hub (pas le mot de passe) |
| `SONAR_TOKEN` | Token généré sur sonarcloud.io |
| `SERVER_HOST` | IP de ton serveur Linux |
| `SERVER_USER` | Utilisateur SSH (ex: ubuntu) |
| `SERVER_SSH_KEY` | Clé privée SSH (contenu du fichier id_ed25519) |

---

## Détail du rollback automatique

```bash
# 1. Sauvegarde de l'image actuellement en prod
PREVIOUS_TAG=$(docker ps --filter name=cicd-rest-api --format "{{.Image}}")

# 2. Déploiement de la nouvelle image
docker run -d --name cicd-rest-api ... nouvelle-image

# 3. Health check sur /health
HTTP_STATUS=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:5000/health)

# 4. Si l'app ne répond pas 200 → rollback
if [ "$HTTP_STATUS" != "200" ]; then
    docker run -d ... $PREVIOUS_TAG  # retour à l'ancienne image
fi
```

---

## Axes d'amélioration identifiés

- Ajouter des notifications Slack en cas d'échec du pipeline
- Mettre en place GitOps avec ArgoCD pour le déploiement déclaratif
- Passer sur un registry privé (ex: GitLab Container Registry)
- Ajouter un scan de vulnérabilités Docker avec Trivy

---

*Projet réalisé dans le cadre de ma formation ingénieur à l'ESEO Vélizy — spécialisation DevOps.*
