# verifie que les trois parties du projet s'importent depuis src
import analytics
import app
import data


def test_packages_import():
    assert data is not None
    assert analytics is not None
    assert app is not None
