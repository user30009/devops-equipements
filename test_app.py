from app import app

client = app.test_client()


def test_accueil():
    assert client.get('/').status_code == 200


def test_equipements():
    response = client.get('/equipements')
    assert response.status_code == 200
    assert len(response.get_json()) == 5


def test_stock():
    response = client.get('/stock')
    assert response.status_code == 200
    assert response.get_json()['valeur_stock'] == 190500


def test_health():
    response = client.get('/health')
    assert response.status_code == 200
    assert response.get_json()['status'] == 'OK'
