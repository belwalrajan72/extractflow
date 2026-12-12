from fastapi.testclient import TestClient


from  app.main import app



def test_health_live():
    with TestClient(app) as client : 

        response = client.get("health/live")
        assert response.status_code == 200 
        assert response.json() == {"status": "ok"}


def test_root(): 
    with TestClient(app) as client : 
        response = client.get("/")
        assert response.status_code == 200 
        assert response.json() == {"message" : "ExtractFlow API"}

def test_documents(): 
    with TestClient(app) as client : 
        response = client.post("documents")
        response.status_code == 200 
        