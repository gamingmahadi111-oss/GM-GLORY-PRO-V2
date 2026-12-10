# Railway web entry point for GM GLORY PRO.
import os
from aiohttp import web
from app import create_web_app


def main():
    port = int(os.environ.get("PORT", "20000"))
    application = create_web_app()
    print(f"GM GLORY PRO web server listening on 0.0.0.0:{port}", flush=True)
    web.run_app(application, host="0.0.0.0", port=port, print=None)


if __name__ == "__main__":
    main()
