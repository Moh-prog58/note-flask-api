from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_bcrypt import Bcrypt
from flask_restful import Api
from dotenv import load_dotenv

load_dotenv()

db = SQLAlchemy()
migrate = Migrate()
bcrypt = Bcrypt()

def create_app():
    app = Flask(__name__)
    app.config.from_object('app.config.Config')
    
    db.init_app(app)
    migrate.init_app(app, db)
    bcrypt.init_app(app)
    
    api = Api(app)
    
    from app.routes.auth import Signup, Login, Logout, CheckSession
    from app.routes.notes import NoteList, NoteResource
    
    # No /api prefix - frontend calls these directly
    api.add_resource(Signup, '/signup')
    api.add_resource(Login, '/login')
    api.add_resource(Logout, '/logout')
    api.add_resource(CheckSession, '/check_session')
    api.add_resource(NoteList, '/notes')
    api.add_resource(NoteResource, '/notes/<int:note_id>')
    
    return app