from html import escape
from os import getenv

SITE_NAME = "TeknikKarya"
SITE_URL = getenv("SITE_URL", "https://teknikkarya.up.railway.app").rstrip("/")

def canonical(path: str = "/") -> str:
    return f"{SITE_URL}/{path.lstrip('/')}"

def organization_schema() -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": SITE_NAME,
        "url": SITE_URL,
        "description": "Panduan CNC, permesinan, fabrikasi, dan teknologi bengkel."
    }

def sitemap_xml(paths: list[str]) -> str:
    urls = "".join(
        f"<url><loc>{escape(canonical(path))}</loc></url>" for path in paths
    )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        f"{urls}</urlset>"
    )
