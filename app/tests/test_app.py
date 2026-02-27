def test_heatlh(client):
     response = client.get("/health")
     assert response.status_code == 200
    

