# GM GLORY PRO — Railway deployment

Railway web start command: `python railway_start.py` (also configured in `Procfile`).
The entry point binds to `0.0.0.0` and reads Railway's `PORT` environment variable.

Set `ADMIN_PASSWORD` in Railway Variables to a strong private password before deployment.
Do not commit `.env`, account data, tokens, device data, or user data. Runtime JSON state files are initialized empty in this package.

The original `app.py` Termux CLI launcher is preserved. Railway starts the aiohttp dashboard through `railway_start.py`.
