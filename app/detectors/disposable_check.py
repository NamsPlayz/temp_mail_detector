import dns.resolver
import requests
import os
from ..config import Config

# Load disposable domain list
def load_disposable_domains(file_path: str = None):
    if file_path is None:
        file_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "..", "data", "disposable_domains.txt")
        # normalize path
        file_path = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "..", "data", "disposable_domains.txt"))
    try:
        with open(file_path, "r") as f:
            return set([line.strip().lower() for line in f if line.strip() and not line.startswith("#")])
    except Exception:
        # fallback minimal list
        return {"10minutemail.com","tempmail.io","mailinator.com"}

DISPOSABLE_DOMAINS = load_disposable_domains()

def is_disposable_email(email: str):
    """
    Returns (bool, reason)
    """
    if not isinstance(email, str) or "@" not in email:
        return True, "invalid-format"
    try:
        local, domain = email.lower().split("@", 1)
    except ValueError:
        return True, "invalid-format"

    # 1️⃣ Local list check
    if domain in DISPOSABLE_DOMAINS:
        return True, "in-local-blacklist"

    # 2️⃣ MX Record check
    try:
        dns.resolver.resolve(domain, "MX")
    except Exception:
        return True, "no-mx-record"

    # 3️⃣ Optional API verification
    if Config.TEMPMAIL_API_KEY:
        try:
            resp = requests.get(
                f"{Config.TEMPMAIL_API_URL}/check/",
                params={"email": email, "apikey": Config.TEMPMAIL_API_KEY},
                timeout=5,
            )
            data = resp.json()
            if data.get("disposable", False):
                return True, "3rd-party-api"
        except Exception:
            # ignore API failures (don't block legit)
            pass

    return False, "legit"
