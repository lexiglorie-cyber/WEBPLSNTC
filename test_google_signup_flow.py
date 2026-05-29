import sys

import pytest

sys.path.insert(0, 'web-tbmops')
import app as app_module


@pytest.fixture
def client(monkeypatch):
    app_module.app.config.update(
        TESTING=True,
        SQLALCHEMY_DATABASE_URI='sqlite:///:memory:',
        WTF_CSRF_ENABLED=False,
    )
    with app_module.app.app_context():
        app_module.db.drop_all()
        app_module.db.create_all()

    monkeypatch.setattr(app_module.id_token, 'verify_oauth2_token', lambda *args, **kwargs: {
        'email': 'google.user@example.com',
        'name': 'Google User',
        'sub': 'google-user-123',
        'aud': app_module.app.config['GOOGLE_CLIENT_ID'],
    })
    monkeypatch.setattr(app_module, 'send_verification_email', lambda *args, **kwargs: True)

    with app_module.app.test_client() as client:
        yield client


def test_google_signup_returns_verification_handoff(client):
    response = client.post('/auth/google', json={'credential': 'fake-token'})

    assert response.status_code == 403
    payload = response.get_json()
    assert payload['success'] is False
    assert payload['needs_verification'] is True
    assert payload['email'] == 'google.user@example.com'
