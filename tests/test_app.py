from app import app

def test_homepage():
    tester = app.test_client()
    response = tester.get("/")
    
    assert response.status_code == 200

    data = response.get_json()
    assert data["application"] == "Her Inner Bloom"
    assert data["status"] == "running"
def test_health():
    tester = app.test_client()
    response = tester.get("/health")

    assert response.status_code == 200

    data = response.get_json()
    assert data["status"] == "healthy"