import base64
import hashlib
import hmac
import json
import struct
import time
import urllib.error
import urllib.request

EMAIL = "mkdelvan9@gmail.com"  # use the exact same email everywhere
GIST_URL = "https://gist.github.com/mucheru-delvan/8db0afbed0425b83f06297a5a07d114e"
URL = "https://api.challenge.hennge.com/challenges/backend-recursion/004"


def totp(secret: str, digits: int = 10, step: int = 30) -> str:
    counter = int(time.time()) // step
    msg = struct.pack(">Q", counter)
    digest = hmac.new(secret.encode("ascii"), msg, hashlib.sha512).digest()
    offset = digest[-1] & 0x0F
    code = struct.unpack(">I", digest[offset:offset + 4])[0] & 0x7FFFFFFF
    return str(code % (10 ** digits)).zfill(digits)


def main():
    secret = EMAIL + "HENNGECHALLENGE004"
    password = totp(secret)

    token = base64.b64encode(f"{EMAIL}:{password}".encode()).decode()
    body = json.dumps({
        "github_url": GIST_URL,
        "contact_email": EMAIL,
        "solution_language": "python",
    }).encode()

    req = urllib.request.Request(
        URL,
        data=body,
        method="POST",
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Basic {token}",
        },
    )

    try:
        with urllib.request.urlopen(req) as resp:
            print(resp.status, resp.read().decode())
    except urllib.error.HTTPError as e:
        print(e.code, e.read().decode())


if __name__ == "__main__":
    main()