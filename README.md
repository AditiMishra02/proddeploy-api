# ProdDeploy – Production-Ready CI/CD Pipeline for Python API (Cloud | DevOps)

ProdDeploy is a production-style backend microservice built using **Flask**, containerized with **Docker**, integrated with a **GitHub Actions CI pipeline**, and deployed on **AWS EC2**.

This project demonstrates a complete DevOps workflow:

**Local Development → Dockerization → CI Automation → Cloud Deployment**

---

## Features

* Health check endpoint (`/health`)
* JWT-based authentication (`/login`)
* Protected route (`/items`)
* Structured logging for observability
* Dockerized application
* CI pipeline using GitHub Actions
* Deployed on AWS EC2 and publicly accessible

---

## Project Structure

```
proddeploy-api/
│
├── app/
│   ├── __init__.py
│   ├── routes.py
│   ├── auth.py
│   └── utils.py
│
├── Dockerfile
├── requirements.txt
└── run.py
```

---

## Dockerization

Build Docker image:

```
docker build -t proddeploy-api .
```

Run container:

```
docker run -p 5000:5000 proddeploy-api
```

---

##CI Pipeline (GitHub Actions)

On every push to the `main` branch:

1. Code is checked out
2. Dependencies are installed
3. Docker image is built automatically

Workflow file location:

```
.github/workflows/ci.yml
```

---

## AWS Deployment Steps

1. Launch Ubuntu EC2 instance
2. Install Docker on EC2
3. Clone GitHub repository
4. Build Docker image on EC2
5. Run container and expose port 5000

Access the running service:

```
http://<EC2-PUBLIC-IP>:5000/health
```

---

## API Endpoints

### Health Check

```
GET /health
```

### Login (Generate JWT Token)

```
POST /login
{
  "username": "aditi"
}
```

### Protected Route

```
GET /items
Authorization: <JWT_TOKEN>
```

---

## What This Project Demonstrates

* Writing production-structured backend services
* Containerization using Docker
* Implementing Continuous Integration using GitHub Actions
* Deploying containerized services to AWS EC2
* Configuring servers and managing Docker environments
* Understanding real-world DevOps deployment flow

---

## Outcome

This project proves the ability to:

* Build backend services
* Containerize applications
* Automate builds using CI pipelines
* Deploy and run services on cloud infrastructure

---

**Tech Stack:** Python, Flask, Docker, GitHub Actions, AWS EC2, Linux, Bash



