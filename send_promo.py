#!/usr/bin/env python3
"""Send the fixed GoatBuy promotion to a Discord webhook."""

import json
import os
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

SHOP_URL = "https://goatbuyeu.com/"


def public_asset_url(filename: str) -> str:
    base = os.environ.get("ASSET_BASE_URL", "").rstrip("/")
    if not base:
        repository = os.environ.get("GITHUB_REPOSITORY", "").strip()
        branch = os.environ.get("GITHUB_REF_NAME", "main").strip()
        if not repository:
            raise ValueError("Set ASSET_BASE_URL or run in a GitHub Actions repository.")
        base = f"https://raw.githubusercontent.com/{repository}/{branch}/assets"
    return f"{base}/{filename}"


def payload() -> dict:
    return {
        "username": "GoatBuy",
        "avatar_url": public_asset_url("avatar.png"),
        "embeds": [{
            "title": "🐐 Prêt à payer moins cher ?",
            "url": SHOP_URL,
            "description": (
                "Tes prochains bons plans commencent ici.\n\n"
                "✨ **30 % de réduction appliqués automatiquement**\n"
                "dès la création de ton compte\n"
                "🎟️ **380 € de coupons disponibles**\n"
                "📦 **Livraison à 10 €/kg**\n\n"
                f"[DÉCOUVRIR GOATBUY →]({SHOP_URL})"
            ),
            "color": 0xF5B800,
            "image": {"url": public_asset_url("banner.webp")},
            "footer": {"text": "GoatBuy • Crée ton compte et profite des avantages"},
        }],
    }


def main() -> int:
    try:
        message = payload()
    except ValueError as exc:
        print(f"Configuration invalide : {exc}", file=sys.stderr)
        return 2

    if "--dry-run" in sys.argv:
        print(json.dumps(message, ensure_ascii=False, indent=2))
        return 0

    webhook_url = os.environ.get("DISCORD_WEBHOOK_URL", "").strip()
    if not webhook_url:
        print("Configuration invalide : DISCORD_WEBHOOK_URL est absent.", file=sys.stderr)
        return 2
    if not webhook_url.startswith("https://"):
        print("Configuration invalide : DISCORD_WEBHOOK_URL doit utiliser HTTPS.", file=sys.stderr)
        return 2

    request = Request(
        webhook_url,
        data=json.dumps(message, ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type": "application/json", "User-Agent": "GoatBuyPromo/1.0"},
        method="POST",
    )
    try:
        with urlopen(request, timeout=20) as response:
            if response.status not in (200, 201, 204):
                print(f"Discord a répondu avec le statut inattendu {response.status}.", file=sys.stderr)
                return 1
        print("Message promotionnel publié avec succès (HTTP 2xx).")
        return 0
    except HTTPError as exc:
        print(f"Échec Discord : HTTP {exc.code}. Vérifiez le webhook et le payload.", file=sys.stderr)
    except (URLError, TimeoutError, OSError) as exc:
        # Do not print exception details: they may include the webhook URL.
        print(f"Échec de connexion à Discord ({type(exc).__name__}).", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
