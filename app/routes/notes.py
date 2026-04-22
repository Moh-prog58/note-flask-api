from flask import request, session
from flask_restful import Resource
from app import db
from app.models import Note

def get_current_user_id():
    return session.get('user_id')

class NoteList(Resource):
    def get(self):
        user_id = get_current_user_id()
        if not user_id:
            return {"error": "Unauthorized - Please login first"}, 401
        
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 5, type=int)
        
        paginated = Note.query.filter_by(user_id=user_id).paginate(
            page=page, per_page=per_page, error_out=False
        )
        
        result = [{
            "id": n.id,
            "title": n.title,
            "content": n.content,
            "created_at": n.created_at.isoformat() if n.created_at else None
        } for n in paginated.items]
        
        return {
            "notes": result,
            "total": paginated.total,
            "pages": paginated.pages,
            "current_page": paginated.page
        }, 200

    def post(self):
        user_id = get_current_user_id()
        if not user_id:
            return {"error": "Unauthorized - Please login first"}, 401

        data = request.get_json()
        if not data or not data.get('title') or not data.get('content'):
            return {"error": "Title and content are required"}, 400

        note = Note(
            title=data['title'],
            content=data['content'],
            user_id=user_id
        )
        db.session.add(note)
        db.session.commit()

        return {"message": "Note created successfully", "id": note.id}, 201

class NoteResource(Resource):
    def get(self, note_id):
        user_id = get_current_user_id()
        if not user_id:
            return {"error": "Unauthorized"}, 401
        
        note = Note.query.filter_by(id=note_id, user_id=user_id).first()
        if not note:
            return {"error": "Note not found or not yours"}, 404
        
        return {
            "id": note.id,
            "title": note.title,
            "content": note.content,
            "created_at": note.created_at.isoformat() if note.created_at else None
        }, 200

    def put(self, note_id):
        user_id = get_current_user_id()
        if not user_id:
            return {"error": "Unauthorized"}, 401
        
        note = Note.query.filter_by(id=note_id, user_id=user_id).first()
        if not note:
            return {"error": "Note not found or not yours"}, 404

        data = request.get_json()
        if data:
            note.title = data.get('title', note.title)
            note.content = data.get('content', note.content)
            db.session.commit()
            return {"message": "Note updated successfully"}, 200
        return {"error": "No data provided"}, 400

    def delete(self, note_id):
        user_id = get_current_user_id()
        if not user_id:
            return {"error": "Unauthorized"}, 401
        
        note = Note.query.filter_by(id=note_id, user_id=user_id).first()
        if not note:
            return {"error": "Note not found or not yours"}, 404

        db.session.delete(note)
        db.session.commit()
        return {"message": "Note deleted successfully"}, 200