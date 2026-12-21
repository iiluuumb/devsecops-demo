# devsecops-demo

Petite application web Python (Flask + SQLite) avec une chaîne CI/CD GitHub Actions qui contrôle sa sécurité à chaque modification.

## Ce que fait la chaîne

| Workflow | Rôle |
|---|---|
| CI | Lint (flake8), tests (pytest), build de l'image Docker |
| Security | Secrets (Gitleaks), SAST (Bandit, Semgrep), SCA et image (Trivy), SBOM (Syft), IaC (Checkov) |
| Publish | Push sur ghcr.io, signature Cosign, vérification |
| DAST | Vérification de la signature, déploiement Terraform, attaque OWASP ZAP |

La branche `main` est protégée : Pull Request obligatoire, six contrôles requis, contournement interdit.

## Démarrage rapide

```powershell
git clone https://github.com/iiluuumb/devsecops-demo.git
cd devsecops-demo
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt -r requirements-dev.txt
python -m app.main
```

Routes : `/`, `/health`, `/user?name=admin` (http://127.0.0.1:5000).

Avec Docker : `docker compose up --build`

Tests et lint : `flake8 app tests` puis `pytest`

## Contribuer

1. `git checkout -b ma-modification`
2. Modifier, puis `flake8 app tests` et `pytest`
3. `pre-commit install` (Gitleaks et flake8 avant chaque commit)
4. Push, ouvrir une Pull Request, attendre les contrôles verts, fusionner

## Structure

```
app/                 application Flask
tests/               tests pytest
terraform/main.tf    déploiement du staging
Dockerfile, docker-compose.yml
.github/workflows/   main.yml, security.yml, publish.yml, dast.yml
.github/CODEOWNERS, dependabot.yml
.pre-commit-config.yaml
```

Documentation complète : guide développeur, politique de sécurité et rapports dans les documents du projet.
