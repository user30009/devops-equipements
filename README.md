# DEVOPS.equi
Projet pédagogique CI/CD — Pr. Achraf Chakir BARAKA.

Importer les fichiers à la racine du dépôt GitHub, en conservant `.github/workflows/pipeline.yml`. Utiliser la branche `main`. Ouvrir Actions pour suivre le pipeline.

Routes : `/`, `/equipements`, `/stock` (190500 DH), `/health`.

Le pipeline teste le code, construit et teste le conteneur puis publie l'image sur GHCR depuis main. Le déploiement local reste manuel.

Avec Docker : `docker run -d --name equipements -p 5000:5000 ghcr.io/USERNAME/devops.equi:latest` (remplacer USERNAME par le compte en minuscules ; authentification nécessaire si image privée).
