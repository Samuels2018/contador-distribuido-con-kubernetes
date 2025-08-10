Distributed Counter Application

https://via.placeholder.com/800x400.png?text=Microservices+Architecture+Diagram
Overview

The distributed counter application is a web-based system that maintains a shared counter value across multiple service instances. This project demonstrates cloud-native application architecture using Flask, Redis, and Kubernetes deployment strategies.
Purpose and Scope

The application serves as a demonstration of microservices architecture patterns with core functionality including:

    Web-based counter display with automatic refresh

    User-initiated counter increment operations

    Persistent state management across service restarts

    Multi-replica deployment with load balancing

High-Level Architecture

The system follows a three-tier microservices architecture:
text

[Web Browser] 
    │
    ▼
[Frontend Service (Flask)] 
    │
    ▼
[Backend API Service (Flask)] 
    │
    ▼
[Redis Data Storage]

Application Data Flow

    Periodic Counter Retrieval (every 2 seconds):

        Browser → Frontend → Backend API → Redis → Backend → Frontend → Browser

    User-Initiated Increment:

        Browser → Frontend → Backend API → Redis → Backend → Frontend → Browser

Technology Stack
Layer	Technology	Component	Purpose
Frontend	Flask + HTML/JS	frontend/app.py	User interface and API proxy
Backend	Flask + Redis client	backend/app.py	Business logic and data access
Data	Redis	redis-service	Persistent counter storage
Infrastructure	Kubernetes	Deployments/Services	Container orchestration
Containerization	Docker	Dockerfile configs	Application packaging

Key Dependencies:

    Flask web framework

    Redis Python client

    Axios HTTP client

    Kubernetes services for internal networking

Key System Characteristics
Distributed Architecture

    Multi-instance deployment: Frontend (2 replicas), Backend (3 replicas)

    Stateless application services with persistent state managed in Redis

    Kubernetes DNS-based service resolution (redis-service hostname)

Real-time Updates

    Automatic refresh every 2 seconds via setInterval(updateCounter, 2000)

    Immediate feedback on user increments

    Shared counter state visible across all service instances

Configuration Management

    Environment variables for service configuration (REDIS_HOST, REDIS_PORT)

    Internal communication via Kubernetes service names

    Resource management with CPU/memory limits

Related Documentation

For implementation details, refer to:

    Frontend Service Implementation

    Backend API Service

    Data Storage Layer Configuration

    Kubernetes Deployment

    Development Environment Setup

Getting Started

See Development Environment Setup for local deployment instructions.

# Sample deployment command
kubectl apply -f k8s/deployment.yaml