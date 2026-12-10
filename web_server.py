# Run the aiohttp dashboard/API server without entering the Termux CLI mode.
import os
import aiohttp.web
import app as guild_app

if __name__ == '__main__':
    host = os.environ.get('WEB_HOST', '0.0.0.0')
    port = int(os.environ.get('PORT', '20000'))
    print(f'JXE GLORY web server listening on http://127.0.0.1:{port}')
    aiohttp.web.run_app(guild_app.create_web_app(), host=host, port=port, access_log=None)
