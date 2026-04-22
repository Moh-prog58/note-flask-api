Notes Productivity API
- A simple Flask REST API backend for a personal Notes app with full user authentication.

Description
- Users can register, log in, and manage their personal notes. Each user can only see and edit their own notes.

Installation
- pip install -r requirements.txt
- pip install python-dotenv
- python seed.py


Run the App
-python run.py

Register
- Add a new HTTP request
- Name it: register
- Method: POST
- URL: http://127.0.0.1:5000/signup
- Go to Body → select raw → pick JSON
- Enter your details:
{
  "username": "Amos Muraki",
  "password": "woo123",
  "password_confirmation": "woo123"
}
- Then send
- Output: `{"id": 1, "username": "Amos Muraki"}`

Login
- Add a new HTTP request
- Name it: login
- Method: POST
- URL: http://127.0.0.1:5000/login
- Go to Body → select raw → pick JSON
- Enter the same details as register:
{
  "username": "Amos Muraki",
  "password": "woo123"
}
- Then send
- Output: `{"id": 1, "username": "Amos Muraki"}`

Check Session
- Add a new HTTP request
- Name it: check session
- Method: GET
- URL: http://127.0.0.1:5000/check_session
- Then send
- Output: `{"id": 1, "username": "Amos Muraki"}`

Create Note
- Add a new HTTP request
- Name it: create note
- Method: POST
- URL: http://127.0.0.1:5000/notes
- Go to Body → select raw → pick JSON
- Write your note:
{
  "title": "stand up",
  "content": "join class at 8:50 am"
}
- Then send
- Output: `{"message": "Note created successfully", "id": 6}`

Get All Notes (with Pagination)
- Add a new HTTP request
- Name it: get notes
- Method: GET
- URL: http://127.0.0.1:5000/notes?page=1
- Then send
- Output:
{
  "notes": [
    {
      "id": 1,
      "title": "stand up",
      "content": "join class at 8:50 am",
      "created_at": "2026-04-20T10:38:21.737471"
    }
  ],
  "total": 1,
  "pages": 1,
  "current_page": 1
} 

Update Note
- Add a new HTTP request
- Name it: update note
- Method: PUT
- URL: http://127.0.0.1:5000/notes/1
- Go to Body → select raw → pick JSON
- Enter the updated details:
{
  "title": "updated title",
  "content": "updated content"
}
- Then send
- Output: `{"message": "Note updated successfully"}`

 Delete Note
- Add a new HTTP request
- Name it: delete
- Method: DELETE
- URL: http://127.0.0.1:5000/notes/1
- Then send
- Output: `{"message": "Note deleted successfully"}`

Logout
- Add a new HTTP request
- Name it: logout
- Method: DELETE
- URL: http://127.0.0.1:5000/logout
- Then send
- Output: `{}`

