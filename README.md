# Hardcoded Secrets Detection Demo

This is a simple demo project showing how to detect hardcoded secrets/credentials in a Python/Flask application using GitHub Actions and [Trivy](https://github.com/aquasecurity/trivy). It is a Flask app with a deliberately hardcoded secret key. The GitHub Actions workflow runs Trivy's secret scanner on every push and pull request to the main branch, and fails if any secrets are detected.

## How it works

- The Flask app (`app.py`) contains a hardcoded `app.secret_key` – a common security mistake.
- Trivy scans the entire repository for patterns that resemble secrets (API keys, passwords, tokens, etc.).
- If a secret is found, the GitHub Actions workflow fails, preventing the code from being merged or deployed.
- Trivy detected the hardcoded secret as a Stripe Secret Key (pattern: `sk_live_*`) and marked it as CRITICAL severity.

## Files

- `app.py`: Simple Flask application with a hardcoded secret.
- `requirements.txt`: Python dependencies (Flask).
- `.github/workflows/secret-scan.yml`: GitHub Actions workflow that runs Trivy's secret scanner on each push/PR to `main`.

## Running Locally

1. Clone the repository.
2. Create a virtual environment: `python3 -m venv venv`
3. Activate the virtual environment: `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Run the app: `python3 app.py`
6. Visit `http://localhost:5555` to see the app running.

## GitHub Actions Setup

1. Push this code to a GitHub repository (public or private).
2. The workflow will automatically run on every push to `main` and on pull requests targeting `main`.
3. The workflow will fail, and you'll see a red ❌ in the Actions tab showing the secret detection results.

> **Note:** Trivy works for both public and private repositories without any additional setup or licensing requirements.

## Expected Result

When you push this code (with the hardcoded secret), Trivy's secret scanner will detect the secret key and the workflow will fail. 

Example Trivy output:
```
app.py (secrets)
================
Total: 1 (MEDIUM: 0, HIGH: 0, CRITICAL: 1)

CRITICAL: Stripe (stripe-secret-token)
════════════════════════════════════════
Stripe Secret Key
────────────────────────────────────────
 app.py:6
────────────────────────────────────────
   6 [ app.secret_key = '****************************************'
```

To fix it, you should remove the hardcoded secret and use environment variables or a secrets manager instead.

Example fix:

```python
import os
# ...
app.secret_key = os.environ.get('SECRET_KEY')
```

Then, set the `SECRET_KEY` environment variable in your deployment environment or GitHub Actions secrets.