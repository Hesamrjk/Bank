Activity 5: Test Cases and CI/CD Pipeline

1. Test Cases

Test ID| Description| Expected Result
TC01| Test homepage endpoint| 200 OK
TC02| Test GET /api/users| 200 OK
TC03| Test GET /api/tasks| 200 OK
TC04| Test invalid endpoint| 404 Not Found
TC05| Check API response format| Valid JSON Response

2. CI/CD Pipeline Flow

     Developer
         |
         v
     Push Code
         |
         v
      Build
         |
         v
       Test
         |
    +----+----+
    |         |
  PASS       FAIL
    |         |
    v         v
 Docker     Stop
  Build    Pipeline
    |
    v
 Deploy / Run
    |
    v
  Container

3. Test Failure Stage

If any test fails during the Test stage, the pipeline stops and does not continue to Docker Build or Deployment.

4. Pipeline and Docker Relationship

Docker is used to package the application and its dependencies into an Image.

After successful tests, the pipeline builds a Docker Image and runs it inside a Container to provide a consistent environment.
