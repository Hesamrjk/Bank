Activity 3: API Contract

1. Project Resources

Users

- id
- name
- email

Tasks

- id
- title
- description
- status
- userId

2. Endpoints, Methods and Status Codes

Resource| Endpoint| Method| Status Code
Users| /api/users| GET| 200 OK
Users| /api/users| POST| 201 Created
Users| /api/users/{id}| GET| 200 OK, 404 Not Found
Users| /api/users/{id}| PUT| 200 OK, 404 Not Found
Users| /api/users/{id}| DELETE| 204 No Content, 404 Not Found
Tasks| /api/tasks| GET| 200 OK
Tasks| /api/tasks| POST| 201 Created
Tasks| /api/tasks/{id}| GET| 200 OK, 404 Not Found
Tasks| /api/tasks/{id}| PUT| 200 OK, 404 Not Found
Tasks| /api/tasks/{id}| DELETE| 204 No Content, 404 Not Found

3. Architecture Diagram

          Client
             |
             v
          REST API
             |
           Router
             |
       +-----+-----+
       |           |
       v           v
 Users Controller  Tasks Controller
       |           |
       +-----+-----+
             |
             v
          Database
       +-----------+
       |   Users   |
       |   Tasks   |
       +-----------+
