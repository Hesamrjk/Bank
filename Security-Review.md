Activity 6: Security Review

1. User Roles and Permissions

Role| Permissions
Admin| Full access to Users and Tasks
Manager| View users, create and manage tasks
Member| View and manage own tasks

2. Sensitive Endpoints

- "POST /api/users" – Create users
- "PUT /api/users/{id}" – Update user information
- "DELETE /api/users/{id}" – Delete users
- "GET /api/users" – Access user information
- "DELETE /api/tasks/{id}" – Delete tasks

3. Security Risks and Solutions

Risk| Solution
Unauthorized access| Implement authentication and authorization
Weak passwords| Enforce strong password policies
SQL Injection| Use parameterized queries
Data leakage| Encrypt sensitive information
Brute-force attacks| Implement rate limiting

4. Security Recommendations

- Use role-based access control (RBAC).
- Validate all user inputs.
- Protect sensitive endpoints.
- Use HTTPS for secure communication.
- Regularly review security settings.
