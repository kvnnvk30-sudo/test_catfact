import pytest
import requests



@pytest.fixture(scope="session")
def client():
    sess=requests.Session()
    sess.url=("https://catfact.ninja")
    sess.headers.update({"Content-Type": "application/json"})
    yield sess
    sess.close()