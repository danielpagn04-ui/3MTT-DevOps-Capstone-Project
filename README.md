# 3MTT DevOps Capstone Project

## Automated CI/CD Pipeline for a Containerized Web Application

### Project Overview
This project demonstrates a practical DevOps workflow for building, testing, containerizing and deploying a web application. The sample application is built with Python and Flask, packaged with Docker, served through Nginx and validated automatically with GitHub Actions.

The project focuses on applying DevOps practices to reduce manual deployment errors and improve consistency, repeatability and software delivery speed.

---

## Problem Statement
Manual application deployment can lead to:
- Inconsistent environments
- Human errors during deployment
- Slow release cycles
- Difficulty validating changes before deployment

This project addresses these challenges by introducing automated testing and containerized application delivery.

---

## Solution
The application source code is maintained in GitHub. Whenever code is pushed to the `main` branch or submitted through a pull request, GitHub Actions automatically:

1. Checks out the source code.
2. Sets up the Python environment.
3. Installs application dependencies.
4. Runs automated tests.
5. Builds a Docker image.
6. Verifies that the Docker image was successfully created.

For local or server deployment, Docker Compose runs the Flask application and Nginx together.

---

## Architecture

```text
Developer
   |
   | git push
   v
GitHub Repository
   |
   v
GitHub Actions (CI)
   |
   +--> Install Dependencies
   |
   +--> Run Automated Tests
   |
   +--> Build Docker Image
   |
   v
Docker Compose Deployment
   |
   +--> Flask Application Container
   |
   +--> Nginx Reverse Proxy Container
   |
   v
End User
```

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Git | Version control |
| GitHub | Source code hosting |
| Python/Flask | Web application |
| Docker | Containerization |
| Docker Compose | Multi-container deployment |
| GitHub Actions | Continuous Integration |
| Nginx | Reverse proxy |
| Pytest | Automated testing |
| Linux | Target deployment environment |

---

## Project Structure

```text
3MTT-DevOps-Capstone-Project/
├── app/
│   ├── app.py
│   ├── requirements.txt
│   └── templates/
│       └── index.html
├── tests/
│   └── test_app.py
├── nginx/
│   └── nginx.conf
├── .github/
│   └── workflows/
│       └── ci.yml
├── Dockerfile
├── docker-compose.yml
├── .gitignore
└── README.md
```

---

## Running the Application Locally

### Option 1: Docker Compose

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/3MTT-DevOps-Capstone-Project.git
cd 3MTT-DevOps-Capstone-Project
```

Start the application:

```bash
docker compose up --build -d
```

Open the application in a browser:

```text
http://localhost
```

Check application health:

```text
http://localhost/health
```

Stop the application:

```bash
docker compose down
```

---

## Running Tests

Install dependencies:

```bash
pip install -r app/requirements.txt
pip install pytest
```

Run:

```bash
pytest tests/ -v
```

---

## CI/CD Pipeline

The GitHub Actions workflow is located at:

```text
.github/workflows/ci.yml
```

The workflow is automatically triggered when:
- Code is pushed to the `main` branch.
- A pull request is created for the `main` branch.

### CI Pipeline Stages

```text
Push / Pull Request
        |
        v
Checkout Code
        |
        v
Install Dependencies
        |
        v
Run Pytest
        |
        v
Build Docker Image
        |
        v
Verify Image
```

---

## Key DevOps Practices Demonstrated

- Version control using Git
- Source code management using GitHub
- Automated testing
- Continuous Integration using GitHub Actions
- Containerization using Docker
- Multi-container deployment using Docker Compose
- Reverse proxy configuration using Nginx
- Application health checking
- Infrastructure consistency and repeatability

---

## Future Improvements

The project can be extended by adding:
- Docker image publishing to GitHub Container Registry or Docker Hub
- Automated deployment to a cloud virtual machine
- Terraform infrastructure provisioning
- Kubernetes deployment
- Monitoring with Prometheus and Grafana
- Centralized logging

---

## Author

**3MTT DevOps Fellow**

This project was developed as a practical capstone demonstration of DevOps automation and containerized application delivery.
