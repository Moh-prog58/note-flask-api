from flask import request, session
from flask_restful import Resource
from app import db
from app.models import User

class Signup(Resource):
    def post(self):
        data = request.get_json()
        
        # Check all fields are present
        if not data or not data.get('username') or not data.get('password'):
            return {"errors": ["Username and password required"]}, 400
        
        # Check password confirmation matches
        if data.get('password') != data.get('password_confirmation'):
            return {"errors": ["Passwords do not match"]}, 400
        
        # Check username not already taken
        if User.query.filter_by(username=data['username']).first():
            return {"errors": ["Username already exists"]}, 400
        
        # Create the user
        user = User(username=data['username'])
        user.set_password(data['password'])
        db.session.add(user)
        db.session.commit()
        
        # Log them in immediately after signup
        session['user_id'] = user.id
        
        # Return user object (not just a message)
        return {"id": user.id, "username": user.username}, 201

class Login(Resource):
    def post(self):
        data = request.get_json()
        
        if not data or not data.get('username') or not data.get('password'):
            return {"errors": ["Username and password required"]}, 400
        
        user = User.query.filter_by(username=data['username']).first()
        
        if user and user.check_password(data['password']):
            session['user_id'] = user.id
            # Return user object
            return {"id": user.id, "username": user.username}, 200
        
        return {"errors": ["Invalid username or password"]}, 401

class Logout(Resource):
    def delete(self):
        # Frontend calls DELETE /logout
        session.pop('user_id', None)
        return {}, 204

class CheckSession(Resource):
    def get(self):
        user_id = session.get('user_id')
        if user_id:
            user = User.query.get(user_id)
            if user:
                # Return user object
                return {"id": user.id, "username": user.username}, 200
        return {"errors": ["Not logged in"]}, 401