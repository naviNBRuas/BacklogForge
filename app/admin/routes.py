from datetime import datetime, timedelta

from flask import render_template, request
from flask_login import login_required

from app.admin import bp
from app.models import AuditLog, Project, User
from app.security import require_role


@bp.route("/")
@login_required
@require_role("admin")
def dashboard():
    return render_template(
        "admin/dashboard.html",
        user_count=User.query.count(),
        project_count=Project.query.count(),
    )


@bp.route("/users")
@login_required
@require_role("admin")
def users():
    return render_template("admin/users.html", users=User.query.order_by(User.created_at).all())


@bp.route("/projects")
@login_required
@require_role("admin")
def projects():
    return render_template(
        "admin/projects.html", projects=Project.query.order_by(Project.created_at).all()
    )


@bp.route("/audit-logs")
@login_required
@require_role("admin")
def audit_logs():
    query = AuditLog.query
    user_id = request.args.get("user_id", type=int)
    action = request.args.get("action", type=str)
    date_from = _parse_date(request.args.get("date_from"))
    date_to = _parse_date(request.args.get("date_to"))
    if date_from:
        query = query.filter(AuditLog.created_at >= date_from)
    if date_to:
        # inclui o dia final inteiro
        query = query.filter(AuditLog.created_at < date_to + timedelta(days=1))
    if user_id:
        query = query.filter(AuditLog.actor_id == user_id)
    if action:
        query = query.filter(AuditLog.action == action)

    logs = query.order_by(AuditLog.created_at.desc()).all()
    return render_template(
        "admin/audit_logs.html", logs=logs, users=User.query.all(), selected_user_id=user_id,
        selected_action=action,
        date_from=request.args.get("date_from", ""), date_to=request.args.get("date_to", ""),
    )


def _parse_date(value):
    try:
        return datetime.strptime(value, "%Y-%m-%d") if value else None
    except ValueError:
        return None
