Application Description: For this class assignment, I will be designing a api for a study tracker app. The student would create an account to the study tracker app and be able to log study sessions, track progress by subject, and set goals. This will help students be more organized in tracking how much time they're studying in their study sessions and set personal goals within their study sessions to help them prepare for exams. 

Resources:
- Users
- Study Sessions
- Subjects
- Time of progress on subject
- Set personal goals

Relationships:
- A single user can have many study sessions (One-to-Many)
- users can have many subjects (Many-to-Many)
- A single user has only one time of progress per study session (One-to-One)
- A single user has only one personal goal per study session (One-to-One)
- There can be multiple study sessions for multiple users (Many-to-Many)
- Study sessions can only have one subject, time of progress, and personal goals (One-to-One)
- Theres only one subject per study session (One-to-One)
- A subject can have many users (One-to-Many)

Design Endpoints:
- Users
    - GET /api/users/{user_id} - get specific profile details for a specific user 
    - PUT api/users/{user_id} - update profile details for a specific user
    - POST /api/users/{user_id} - create new user account
- Study Sessions
    - GET /api/users/{user_id}/study-sessions - retrieve all study sessions logged by a specific user
    - GET /api/study-sessions/{session_id} - retrieve details for a single study session
    - POST /api/study-sessions - post a new study session that includes time of progress and session goals
    - PUT /api/study-sessions/{session_id} - update an existing study session's details, progress time or goals
    - DELETE /api/study-sessions/{session_id} - delete a logged study session
- Subjects
    - POST /api/users/{user_id}/subjects - create a new subject for a specific user
    - GET /api/users/{user_id}/subjects - retrieve all subjects created by the specific user
    - DELETE /api/users/{user_id}/subjects/{subject_id} - delete a specific subject from a users list
- Set personal goals
    - POST /api/users/{user_id}/goals - set personal study goal for the user

Define Schemas:
GET /api/users/{user_id} - Response (200)
{
  "user_id": "integer",
  "username": "string",
  "email": "string",
  "is_active": "boolean",
  "created_at": "datetime"
}
GET /api/study-sessions/{session_id} - Response (200)
{
  "session_id": "integer",
  "user_id": "integer",
  "subject_id": "integer",
  "duration_minutes": "integer",
  "session_goal": "string",
  "is_completed": "boolean",
  "session_date": "datetime"
}
POST /api/users - Response (201)
{
  "username": "string",
  "email": "string",
  "is_active": "boolean",
  "created_at": "datetime"
}
POST /api/study-sessions - Response (201)
{
  "user_id": "integer",
  "subject_id": "integer",
  "duration_minutes": "integer",
  "session_goal": "string",
  "is_completed": "boolean",
  "session_date": "datetime"
}

Authentication Plan: The plan for proof of authentication would require the user to create an account through the study tracker app and then the user would get an api key to use and then generate/edit/post/delete different data as the JWT method to interact with the api.

Error Responses:
POST /api/study-session
- 201 - The request succeeded and a study session was created successfully
- 400 - The server cannot process the request due to client-side errors
- 401 - The request lacks valid authentication credentials for the target resource
- 403 - The server understands the request, but refuses to authorize it
- 500 - A generic error message indicating that the server encountered an unexpected condition that prevented it from fulfilling the request
- 503 - The server is currently unable to handle the request due to temporary overloading or maintenance of the server.