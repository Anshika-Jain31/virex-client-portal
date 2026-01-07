from app import app, db
from models import User

with app.app_context():
    admin = User(name="Admin", email="admin@virex.com", role="admin")
    admin.set_password("admin123")

    client = User(name="Client", email="client@demo.com", role="client")
    client.set_password("client123")

    db.session.add(admin)
    db.session.add(client)
    db.session.commit()

    print("Users created")
