End-to-End DevOps Pipeline on AWS using Terraform, Jenkins and Amazon EKS

Project Overview

This project demonstrates an end-to-end DevOps workflow by automating AWS infrastructure provisioning, application containerization, CI/CD, Kubernetes deployment, autoscaling and monitoring.

A Python Flask application is containerized using Docker, stored in Amazon ECR and deployed to Amazon EKS through a Jenkins CI/CD pipeline. Terraform is used for infrastructure provisioning, while Prometheus and Grafana provide monitoring and visualization.

Architecture

Workflow:

GitHub → Jenkins → Docker Build → Amazon ECR → Amazon EKS → Kubernetes Deployment

Infrastructure and Monitoring:

- Terraform provisions AWS infrastructure and Amazon EKS.
- Kubernetes manages application deployment, services and autoscaling.
- Prometheus collects cluster and application metrics.
- Grafana provides monitoring dashboards and visualization.

Technologies Used

Category| Technologies
Cloud| AWS EC2, VPC, IAM, EKS, ECR
Infrastructure as Code| Terraform
CI/CD| Jenkins, GitHub
Containers| Docker
Container Orchestration| Kubernetes, Amazon EKS
Monitoring| Prometheus, Grafana
Package Management| Helm
Application| Python, Flask
Scripting| Bash, YAML

Key Implementations

1. Infrastructure Provisioning

- Provisioned AWS infrastructure using Terraform.
- Created VPC, public and private subnets, security groups and IAM roles.
- Deployed an Amazon EKS cluster with a managed node group.

2. Docker and Amazon ECR

- Containerized a Python Flask application using Docker.
- Built and tagged Docker images.
- Pushed container images to Amazon ECR.

3. Jenkins CI/CD Pipeline

- Integrated Jenkins with GitHub.
- Automated Docker image building and pushing to Amazon ECR.
- Configured automated application deployment to Amazon EKS.
- Verified deployment success using Kubernetes rollout status.

4. Kubernetes Deployment and Security

- Deployed the application using Kubernetes Deployments and Services.
- Configured Horizontal Pod Autoscaler (HPA) to scale application replicas based on CPU utilization.
- Implemented Kubernetes RBAC using ServiceAccounts, Roles and RoleBindings.

5. Monitoring and Observability

- Installed Prometheus and Grafana using Helm.
- Configured Prometheus to scrape Kubernetes cluster metrics.
- Instrumented the Flask application with custom Prometheus metrics.
- Configured ServiceMonitor for application metrics collection.
- Used Grafana dashboards for monitoring and visualization.

CI/CD Pipeline Workflow

1. Jenkins checks out the application source code from GitHub.
2. Docker builds the application image.
3. Jenkins authenticates with Amazon ECR.
4. The Docker image is pushed to Amazon ECR.
5. Jenkins updates the application image in the Kubernetes Deployment.
6. Kubernetes performs a rolling update.
7. Jenkins verifies successful deployment using rollout status.

Kubernetes Features

- Deployment: Maintains application replicas.
- Service: Exposes the application using a LoadBalancer.
- HPA: Automatically scales replicas based on CPU utilization.
- RBAC: Controls access to Kubernetes resources.

Monitoring

Prometheus collects infrastructure and custom Flask application metrics. Grafana provides dashboards to visualize monitoring data.

Custom application metrics include:

- Total HTTP requests.
- HTTP request status codes.
- Request duration.

Project Outcomes

- Successfully provisioned AWS infrastructure using Terraform.
- Implemented an automated Jenkins CI/CD pipeline.
- Deployed a containerized application on Amazon EKS.
- Tested Kubernetes autoscaling under simulated CPU load.
- Verified Prometheus collection of custom application metrics.
- Implemented Kubernetes role-based access control.

Repository Structure

aws-end-to-end-devops-project/
│
├── app/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
│
├── k8s/
│   ├── deployment.yaml
│   ├── service.yaml
│   ├── hpa.yaml
│   ├── servicemonitor.yaml
│   └── rbac/
│       ├── serviceaccount.yaml
│       ├── role.yaml
│       └── rolebinding.yaml
│
├── Jenkinsfile
├── main.tf
├── eks.tf
├── provider.tf
├── variables.tf
├── outputs.tf
└── README.md

## Author

**Nirmala H B**

DevOps Engineer | AWS | Terraform | Jenkins | Docker | Kubernetes

GitHub: [nirmala-cloud](https://github.com/nirmala-cloud)
