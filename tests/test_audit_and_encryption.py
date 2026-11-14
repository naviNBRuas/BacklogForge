from datetime import datetime, timedelta

from sqlalchemy import text

from app.extensions import db
from app.models import AuditLog, Project, User
from tests.conftest import signup_and_login


def _make_admin(client, app):
    signup_and_login(client, email="admin@example.com", password="password123")
    with app.app_context():
        user = User.query.filter_by(email="admin@example.com").first()
        user.role = "admin"
        db.session.commit()


def test_private_notes_are_encrypted_at_rest_and_decrypted_on_read(app, client):
    signup_and_login(client)
    client.post("/projects/new", data={"name": "P", "description": "d", "private_notes": "segredo-123"})
    with app.app_context():
        raw = db.session.execute(text("SELECT private_notes FROM projects")).scalar()
        assert raw and "segredo-123" not in raw
        assert Project.query.first().private_notes == "segredo-123"
    resp = client.get("/projects/1")
    assert "segredo-123" in resp.get_data(as_text=True)


def test_audit_log_filters_by_period(app, client):
    _make_admin(client, app)
    with app.app_context():
        old = AuditLog(action="old_event", created_at=datetime.utcnow() - timedelta(days=30))
        db.session.add(old)
        db.session.commit()
    today = datetime.utcnow().strftime("%Y-%m-%d")

    recent = client.get(f"/admin/audit-logs?date_from={today}&date_to={today}").get_data(as_text=True)
    assert "old_event" not in recent
    assert "login" in recent

    past = datetime.utcnow() - timedelta(days=31)
    everything = client.get(
        f"/admin/audit-logs?date_from={past:%Y-%m-%d}&date_to={today}"
    ).get_data(as_text=True)
    assert "old_event" in everything
