-A simple Flask REST API backend for a personal Notes app with full user authentication.

-Users can register, log in, and manage their personal notes. Each user can only see and edit their own notes.

-Installation:
 -pip install -r requirements.txt
 -flask db init
 -flask db migrate
 -flask db upgrade
 -python seed.py

-after python run.py

register
-copy the url given
-go to Postman
-add a new HTTP request
-name it register
-method POST
-paste the URL and add /api/register
-then go to body select raw and pick JSON
-enter your details, i.e 
{
  "username": "Amos Muraki",
  "password": "woo123"
}
-then send
-output:   "message": "User created successfully"

login
-add a new HTTP request
-name it login
-method POST
-paste the same URL but add /api/login
-then go to body select raw and pick JSON
-Enter the same details as the register
{
  "username": "Amos Muraki",
  "password": "woo123"
}
-then send
-output:  "message": "Login successful."

add notes
-add a new HTTP request
-name it, create notes
-method POST
-paste the same URL but add /api/notes
-then go to body select raw and pick JSON
-write your note
{
  "title": "stand up",
  "content": "join class at 8:50 am"
}
-then send
-output: "message": "Note created successfully",
         "id": 6

checking notea
-add a new HTTP request
-name it check notes
-method GET
-paste the same URL but add /api/notes
-then send
-output: "id": 5,
        "title": "stand up",
        "content": "Be ready to join",
        "created_at": "2026-04-20T10:38:21.737471"

deleting notes
-add a new HTTP request
-name it delete
-method DELETE
-paste the same URL but add /api/notes and add the id of the note you are deleting /5
-then send
-output: message": "Note deleted successfully."

