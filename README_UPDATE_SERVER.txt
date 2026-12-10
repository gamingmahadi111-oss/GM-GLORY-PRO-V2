JXE GLORY - WEB SERVER + APP UPDATE ADMIN

WHAT WAS ADDED
- web_server.py: starts the aiohttp dashboard server (app.py itself is the Termux CLI launcher).
- /admin-updates: admin page to publish app updates.
- /api/app/update: public JSON endpoint for Android app version checks.
- APK upload support (up to 250 MB), stored as /updates/latest.apk.
- Version name/code, update notes, download URL, social announcement URL and force-update flag.
- Main admin panel now has an App Updates navigation link.

TERMUX START
1. Extract this ZIP into a folder.
2. cd into that folder.
3. Install dependencies:
   pip install -r requirements.txt
4. Set a strong admin password before exposing the server:
   export ADMIN_PASSWORD='YOUR_LONG_RANDOM_PASSWORD'
5. Start the web server:
   python web_server.py
6. Open on the same phone:
   http://127.0.0.1:20000/admin-panel
   http://127.0.0.1:20000/admin-updates

PUBLIC ACCESS
For other people to access it, the server must run on an internet-accessible HTTPS host or be exposed through a secure tunnel/reverse proxy. A localhost address works only on the same device.

ANDROID APP INTEGRATION NOTE
This ZIP contains the Python backend/dashboard, not the Android app's Kotlin/Java source. The server-side update publisher and update-check API are ready, but the Android app itself will not automatically show an update prompt until its Android source is changed to call GET /api/app/update, compare version_code, and display the download_url/social_url/notes. Send the Android Studio project (or APK plus source if available) for that client-side integration.

SECURITY
- Do not leave the default ADMIN_PASSWORD value (JXE). Always set ADMIN_PASSWORD to a strong unique value.
- Use HTTPS for public access.
- Keep accounts.json, token_cache.json, devices.json, users.json and other runtime data private; do not publish this ZIP or those files publicly.
- Uploaded APKs are served from /updates/latest.apk. The update manifest is stored in app_update.json.
