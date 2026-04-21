from flask import request, session
from flask_restful import Resource
from app import db, bcrypt
from app.models import User

class Register(Resource):
    def post(self):
        data = request.get_json()
        if not data or not data.get('username') or not data.get('password'):
            return {"error": "Username and password required"}, 400

        if User.query.filter_by(username=data['username']).first():
            return {"error": "Username already exists"}, 400

        user = User(username=data['username'])
        user.set_password(data['password'])
        db.session.add(user)
        db.session.commit()

        return {"message": "User created successfully"}, 201

class Login(Resource):
    def post(self):
        data = request.get_json()
        if not data or not data.get('username') or not data.get('password'):
            return {"error": "Username and password required"}, 400

        user = User.query.filter_by(username=data['username']).first()
        if user and user.check_password(data['password']):
            session['user_id'] = user.id
            return {"message": "Login successful"}, 200
        
        return {"error": "Invalid credentials"}, 401

class Logout(Resource):
    def post(self):
        session.pop('user_id', None)
        return {"message": "Logged out successfully"}, 200

class CheckSession(Resource):
    def get(self):
        user_id = session.get('user_id')
        if user_id:
            return {"logged_in": True, "user_id": user_id}, 200
        return {"logged_in": False}, 401