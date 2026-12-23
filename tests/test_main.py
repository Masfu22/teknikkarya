from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_homepage():
    response = client.get("/")
    assert response.status_code == 200
    assert "TeknikKarya" in response.text

def test_article_page():
    response = client.get("/artikel/belajar-cnc-turning")
    assert response.status_code == 200
    assert "CNC turning" in response.text

def test_unknown_article_returns_404():
    assert client.get("/artikel/tidak-ada").status_code == 404

def test_tools_page():
    assert client.get("/tools").status_code == 200

def test_services_page():
    assert client.get("/jasa").status_code == 200

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_sitemap():
    response = client.get("/sitemap.xml")
    assert response.status_code == 200
    assert "<urlset" in response.text
    assert "/artikel/belajar-cnc-turning" in response.text
