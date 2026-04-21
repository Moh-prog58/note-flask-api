from app import create_app, db
from app.models import User, Note

app = create_app()

with app.app_context():
    db.create_all() 
    
    if not User.query.filter_by(username="testuser").first():
        user = User(username="testuser")
        user.set_password("password123")
        db.session.add(user)
        db.session.commit()
        
        note1 = Note(
            title="Welcome to my Notes App",
            content="This is my first note. Everything is working!",
            user_id=user.id
        )
        note2 = Note(
            title="Remember to finish the lab",
            content="Complete the Flask backend with authentication and CRUD.",
            user_id=user.id
        )
        db.session.add_all([note1, note2])
        db.session.commit()
        print("Test user and sample notes created!")
    else:
        print("Test user already exists.")
    
    print("Database seeded successfully!")