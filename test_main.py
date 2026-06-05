from main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_countries():
    response = client.get("/countries")
    assert response.status_code == 200
    assert sorted(response.json()) == ["England", "France", "Germany", "Italy", "Peru", "Portugal", "Spain"]


def test_cities_spain():
    """
    Test the /countries/{country}/cities endpoint with Spain as the country.
    
    Verifies that the endpoint returns a 200 status code and returns only
    the cities that exist in the API (Seville).
    """
    response = client.get("/countries/Spain/cities")
    assert response.status_code == 200
    cities_list = response.json()
    assert cities_list == ["Seville"]


def test_cities_england():
    """
    Test the /countries/{country}/cities endpoint with England as the country.
    
    Verifies that the endpoint returns London.
    """
    response = client.get("/countries/England/cities")
    assert response.status_code == 200
    cities_list = response.json()
    assert cities_list == ["London"]


def test_cities_france():
    """
    Test the /countries/{country}/cities endpoint with France as the country.
    
    Verifies that the endpoint returns Paris.
    """
    response = client.get("/countries/France/cities")
    assert response.status_code == 200
    cities_list = response.json()
    assert cities_list == ["Paris"]


def test_cities_germany():
    """
    Test the /countries/{country}/cities endpoint with Germany as the country.
    
    Verifies that the endpoint returns Berlin.
    """
    response = client.get("/countries/Germany/cities")
    assert response.status_code == 200
    cities_list = response.json()
    assert cities_list == ["Berlin"]


def test_cities_peru():
    """
    Test the /countries/{country}/cities endpoint with Peru as the country.
    
    Verifies that the endpoint returns Lima.
    """
    response = client.get("/countries/Peru/cities")
    assert response.status_code == 200
    cities_list = response.json()
    assert cities_list == ["Lima"]


def test_cities_portugal():
    """
    Test the /countries/{country}/cities endpoint with Portugal as the country.
    
    Verifies that the endpoint returns Lisbon and Porto.
    """
    response = client.get("/countries/Portugal/cities")
    assert response.status_code == 200
    cities_list = response.json()
    assert sorted(cities_list) == ["Lisbon", "Porto"]


def test_cities_italy():
    """
    Test the /countries/{country}/cities endpoint with Italy as the country.
    
    Verifies that the endpoint returns Montepulciano.
    """
    response = client.get("/countries/Italy/cities")
    assert response.status_code == 200
    cities_list = response.json()
    assert cities_list == ["Montepulciano"]