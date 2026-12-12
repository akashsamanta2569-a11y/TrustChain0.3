# Vercel deployment

TrustChain is a Flask app. Vercel detects the Flask application in `app.py` and serves files from `public/`.

## Database and environment

The local development default is SQLite. Vercel functions do not provide persistent local storage, so production uses a PostgreSQL database such as Neon.

Add these environment variables to the Vercel project for Production (and Preview, if needed):

- `DATABASE_URL`: the Neon PostgreSQL connection string, including SSL parameters.
- `SECRET_KEY`: a long random secret used to sign Flask sessions.
- `ADMIN_PASSWORD`: a strong issuer-portal password.

Generate a session secret locally with:

```powershell
python -c "import secrets; print(secrets.token_hex(32))"
```

Keep these values in Vercel's environment-variable settings; do not commit them. The landing page remains available before setup, while sign-in and certificate features report a clear configuration error until their required values are set. Database initialization happens on the first data request. QR codes are generated in memory so no writable local filesystem is required.

## Deploy

1. Import `akashsamanta2569-a11y/TrustChain0.3` from the Vercel dashboard.
2. Add the environment variables above to the project.
3. Deploy the `main` branch.
4. Open the deployment URL and verify the landing page, certificate verification, and issuer sign-in.
