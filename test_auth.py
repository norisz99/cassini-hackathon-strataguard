import os

import requests


CLIENT_ID = os.getenv("CDSE_CLIENT_ID", "<ide kerül a Copernicus/CDSE client id>")
CLIENT_SECRET = os.getenv("CDSE_CLIENT_SECRET", "<ide kerül a Copernicus/CDSE client secret>")
TOKEN_FILE = os.getenv("CDSE_TOKEN_FILE", "token.txt")


if CLIENT_ID.startswith("<") or CLIENT_SECRET.startswith("<"):
    raise SystemExit(
        "Missing Copernicus/CDSE credentials. Set CDSE_CLIENT_ID and "
        "CDSE_CLIENT_SECRET, or copy config/.env.example into your private setup."
    )


url = "https://identity.dataspace.copernicus.eu/auth/realms/CDSE/protocol/openid-connect/token"
payload = {
    "grant_type": "client_credentials",
    "client_id": CLIENT_ID,
    "client_secret": CLIENT_SECRET,
}

print("Connecting to Copernicus Data Space Ecosystem...")
response = requests.post(url, data=payload, timeout=30)

if response.status_code == 200:
    token = response.json().get("access_token")

    with open(TOKEN_FILE, "w", encoding="utf-8") as f:
        f.write(token)

    print(f"Success. Token saved to: {TOKEN_FILE}")
    print(f"Token prefix for verification: {token[:20]}...")
else:
    print(f"Error. Status code: {response.status_code}")
    print(response.text)
