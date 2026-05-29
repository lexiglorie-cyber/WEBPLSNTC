from app import app, db, PendingRegistration, EmailVerification
from datetime import datetime, timedelta
import secrets

app.config['TESTING'] = True
app.config['WTF_CSRF_ENABLED'] = False

with app.app_context():
    db.create_all()
    email = 'verify-test@example.com'
    EmailVerification.query.filter_by(email=email).delete()
    PendingRegistration.query.filter_by(email=email).delete()
    db.session.commit()

    pending = PendingRegistration(
        email=email,
        name='Verify Test',
        password_hash='x',
        google_id='g123',
        is_google_signup=True,
        verification_sent_at=datetime.utcnow(),
    )
    db.session.add(pending)
    db.session.commit()

    token = secrets.token_urlsafe(32)
    verification = EmailVerification(
        email=email,
        token=token,
        expires_at=datetime.utcnow() + timedelta(hours=24),
        used=False,
    )
    db.session.add(verification)
    db.session.commit()

    client = app.test_client()
    resp = client.get('/verify-email/' + token, follow_redirects=False)
    print('status', resp.status_code)
    print('location', resp.headers.get('Location'))
    print('session', dict(client.session_transaction()._session))
