# TrustChain

A hackathon prototype exploring digital credential issuance and verification with SHA-256 hash linking and QR codes.

[Demo deployment](https://trust-chain0-3.vercel.app) · [Deployment guide](DEPLOYMENT.md)

## What it demonstrates

- Issuer sign-in and certificate management workflow.
- Generation of certificate hashes and links to previous records.
- QR-code generation linking to verification.
- Certificate verification via stored hashes.

This is a database-backed, blockchain-inspired prototype, not a decentralized blockchain or a guarantee against certificate fraud. Use demonstration records only.

## Technology

Python · Flask · HTML · CSS · JavaScript · SQLite / PostgreSQL · SHA-256 · QR codes

## Run locally

```bash
git clone https://github.com/akashsamanta2569-a11y/TrustChain0.3.git
cd TrustChain0.3
python -m venv .venv
```

Activate the environment and install:

```bash
python -m pip install -r requirements.txt
```

Configure a strong `SECRET_KEY`, `ADMIN_PASSWORD`, and a valid PostgreSQL `DATABASE_URL` for the issuer and verification workflows, as documented in [DEPLOYMENT.md](DEPLOYMENT.md). Do not commit these values. The application contains a SQLite fallback, but its current route configuration requires database settings for the relevant request paths.

Start the local application:

```bash
python app.py
```

## Project structure

```text
app.py          Flask routes and hash/QR logic
database.py     Database initialization and connections
templates/      Server-rendered pages
public/         Static deployment assets
static/         Local static assets
requirements.txt
DEPLOYMENT.md
```

## Limitations and next steps

The hash chain is a demonstration of record linkage. Audit authentication and integrity validation, add tests and document the threat model before considering production use.
