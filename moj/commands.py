import os
from moj import app, db
from moj.models import User
from werkzeug.security import generate_password_hash


@app.cli.command("init-admin")
def init_admin():
    """Create an initial admin user if it doesn't exist.

    Uses ADMIN_EMAIL and ADMIN_PASSWORD environment variables if set,
    otherwise falls back to admin@example.com / admin123.
    """
    admin_email = os.environ.get("ADMIN_EMAIL", "admin@example.com")
    admin_password = os.environ.get("ADMIN_PASSWORD", "admin123")

    existing = User.query.filter_by(email=admin_email).first()
    if existing:
        print(f"Admin user already exists: {admin_email}")
        return

    # Create a new admin user.
    user = User(username="admin", email=admin_email)

    # Prefer a model helper if it exists; otherwise set the hash directly.
    if hasattr(user, "set_password"):
        user.set_password(admin_password)
    else:
        # Fallback if your User model uses a password_hash field
        user.password_hash = generate_password_hash(admin_password)

    db.session.add(user)
    db.session.commit()
    print(f"Created admin user: {admin_email}")