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
    
    from app.routes.auth import Register, Login, Logout, CheckSession
    from app.routes.notes import NoteList, NoteResource
    
    api.add_resource(Register, '/api/register')
    api.add_resource(Login, '/api/login')
    api.add_resource(Logout, '/api/logout')
    api.add_resource(CheckSession, '/api/check_session')
    api.add_resource(NoteList, '/api/notes')
    api.add_resource(NoteResource, '/api/notes/<int:note_id>')
    
    return app