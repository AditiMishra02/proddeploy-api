# ProdDeploy – Production-Ready CI/CD Pipeline for Python API (Cloud | DevOps)

ProdDeploy is a production-style backend microservice built with Flask, containerized using Docker, integrated with a GitHub Actions CI pipeline, and deployed on AWS EC2.

This project demonstrates end-to-end DevOps workflow: from local development → containerization → automated CI → cloud deployment.

---

## 🚀 Features

- Health check endpoint (`/health`)
- JWT-based authentication (`/login`)
- Protected route (`/items`)
- Structured logging for observability
- Dockerized application
- CI pipeline using GitHub Actions
- Deployed on AWS EC2 and publicly accessible

---

## 🧱 Project Structure

proddeploy-api/
│
├── app/
│ ├── init.py
│ ├── routes.py
│ ├── auth.py
│ └── utils.py
│
├── Dockerfile
├── requirements.txt
└── run.py



---

## 🐳 Dockerization

The application is containerized using Docker.

### Build image

docker build -t proddeploy-api .


### Run container
docker run -p 5000:5000 proddeploy-api


---

## ⚙️ CI Pipeline (GitHub Actions)

On every push to the `main` branch:

1. Code is checked out
2. Dependencies are installed
3. Docker image is built automatically

Workflow file: `.github/workflows/ci.yml`

---

## ☁️ AWS Deployment

Steps followed to deploy on EC2:

1. Launch Ubuntu EC2 instance
2. Install Docker
3. Clone GitHub repository
4. Build Docker image
5. Run container and expose port 5000

Access service:
http://<EC2-PUBLIC-IP>:5000/health


---

## 🔐 API Endpoints

### Health Check

GET /health 


### Login (Get JWT Token)

POST /login
{
"username": "aditi"
}


### Protected Route

GET /items
Authorization: <JWT_TOKEN>


---

## 🧠 What This Project Demonstrates

- Writing production-structured backend services
- Containerization using Docker
- Implementing CI using GitHub Actions
- Deploying services to AWS EC2
- Handling environment setup and server configuration
- Understanding real DevOps deployment flow


