GM GLORY PRO — Railway deployment

All project files are kept in the repository root. Do not upload a ZIP file; extract it and upload the files directly into the root of your GitHub repository.

Railway start command is provided by Procfile: web: python railway_start.py
The HTML pages (login.html, dashboard.html, index.html, admin.html) and guild-emblem.png are served directly from the project root. The app creates its runtime teams/ data folder automatically.

Set PORT through Railway (provided automatically). For production, set ADMIN_PASSWORD in Railway Variables and use a strong unique value.
