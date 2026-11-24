import os

import uvicorn

from .config import load_env

load_env()

uvicorn.run("navidrome_tidal_proxy.app:create_app", factory=True,
            host=os.environ.get("HOST", "127.0.0.1"), port=int(os.environ.get("PORT", "4534")),
            # Real client IPs for the login throttle: only honour X-Forwarded-For from these addresses/CIDRs
            # (your reverse proxy). Default is loopback only; "*" would let anyone spoof their IP.
            forwarded_allow_ips=os.environ.get("TRUSTED_PROXIES") or os.environ.get("FORWARDED_ALLOW_IPS", "127.0.0.1,::1"))
