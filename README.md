Bank Backend

A simple Bank Backend application using Flask and Docker.

Build Image

docker build -t bank-backend .

Run Container with Port Mapping

docker run -d --name bank-container -p 5000:5000 bank-backend

Check Running Container

docker ps

Access the Application

Open the following address in your browser:

http://localhost:5000

Stop Container

docker stop bank-container
