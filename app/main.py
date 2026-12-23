from datetime import date
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse, Response
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.seo import SITE_NAME, canonical, organization_schema, sitemap_xml

BASE_DIR = Path(__file__).resolve().parent
app = FastAPI(
    title=SITE_NAME,
    description="Panduan CNC, permesinan, dan teknologi bengkel.",
    version="1.0.0",
)
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
templates = Jinja2Templates(directory=BASE_DIR / "templates")

ARTICLES = [
    {
        "slug": "belajar-cnc-turning",
        "title": "Mengenal Dasar CNC Turning untuk Pemula",
        "category": "CNC",
        "excerpt": "Pahami sumbu mesin bubut CNC, titik nol, tool, dan alur kerja dasar.",
        "content": [
            ("Apa itu CNC turning?", "CNC turning adalah proses pembubutan dengan gerakan mesin yang dikendalikan program numerik. Benda kerja berputar, sedangkan pahat bergerak mengikuti lintasan yang ditentukan."),
            ("Sumbu dasar", "Pada mesin bubut CNC 2 sumbu, X mengatur arah radial atau diameter dan Z mengatur arah memanjang benda kerja. Arah positif dan titik referensi harus mengikuti manual kontrol mesin."),
            ("Sebelum menjalankan program", "Periksa penjepitan benda kerja, tool offset, work zero, batas gerak, putaran spindle, coolant, dan lakukan simulasi atau dry run sesuai prosedur bengkel.")
        ]
    },
    {
        "slug": "rumus-rpm-mesin-bubut",
        "title": "Rumus RPM Mesin Bubut dan Contoh Perhitungan",
        "category": "Permesinan",
        "excerpt": "Hitung putaran spindle dari kecepatan potong dan diameter benda kerja.",
        "content": [
            ("Rumus dasar", "n = (1000 × Vc) / (π × D). n adalah putaran spindle dalam RPM, Vc adalah kecepatan potong dalam meter per menit, dan D adalah diameter benda kerja dalam milimeter."),
            ("Contoh", "Jika Vc = 100 m/menit dan diameter benda kerja 30 mm, maka n = (1000 × 100) / (3,1416 × 30), hasilnya sekitar 1.061 RPM."),
            ("Catatan keselamatan", "Gunakan nilai Vc sesuai material, jenis pahat, kondisi mesin, dan rekomendasi pabrikan. Pilih tingkat putaran mesin yang tersedia dan aman.")
        ]
    }
]

def common_context(request: Request) -> dict:
    return {
        "request": request,
        "site_name": SITE_NAME,
        "site_url": canonical(),
        "year": date.today().year,
        "organization_schema": organization_schema(),
    }

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={**common_context(request), "articles": ARTICLES},
    )

@app.get("/artikel/{slug}", response_class=HTMLResponse)
async def article(request: Request, slug: str):
    item = next((a for a in ARTICLES if a["slug"] == slug), None)
    if item is None:
        raise HTTPException(status_code=404, detail="Artikel tidak ditemukan")
    return templates.TemplateResponse(
        request=request,
        name="article.html",
        context={**common_context(request), "article": item},
    )

@app.get("/tools", response_class=HTMLResponse)
async def tools_page(request: Request):
    return templates.TemplateResponse(request=request, name="tools.html", context=common_context(request))

@app.get("/jasa", response_class=HTMLResponse)
async def services_page(request: Request):
    return templates.TemplateResponse(request=request, name="services.html", context=common_context(request))

@app.get("/health")
async def health():
    return {"status": "ok", "service": SITE_NAME, "version": app.version}

@app.get("/robots.txt", response_class=Response)
async def robots():
    body = f"User-agent: *\\nAllow: /\\nSitemap: {canonical('/sitemap.xml')}\\n"
    return Response(content=body, media_type="text/plain")

@app.get("/sitemap.xml", response_class=Response)
async def sitemap():
    paths = ["/", "/tools", "/jasa"] + [f"/artikel/{a['slug']}" for a in ARTICLES]
    return Response(content=sitemap_xml(paths), media_type="application/xml")
