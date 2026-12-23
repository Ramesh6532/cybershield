# CyberShield – Cybersecurity Awareness & Protection Platform

## Application Screenshot

![CyberShield Homepage](screenshots/cybershield-homepage.webp)

## Jenkins CI/CD Pipeline

![Jenkins Pipeline Success](screenshots/jenkins-pipeline.webp)

## Kubernetes Deployment

![Kubernetes Deployment](screenshots/kubernetes-deployment.webp)

## Grafana Monitoring

### CPU and Memory Usage

![Grafana CPU and Memory](screenshots/grafana-monitoring-1.webp)

### HTTP Request Rate and Application Health

![Grafana HTTP Requests and Health](screenshots/grafana-monitoring-2.webp)



CyberShield is a web-based cybersecurity application built with Python and Flask. It helps users identify potentially suspicious URLs, evaluate password strength, recognize common online scams, and analyze suspicious messages.



The project also demonstrates an end-to-end DevOps workflow using Docker, Jenkins, Kubernetes, Helm, Prometheus, and Grafana.



## Features



- **URL Scanner:** Analyzes submitted URLs for potentially suspicious characteristics.

- **Password Strength Checker:** Evaluates password strength and provides feedback.

- **Scam Awareness Centre:** Provides information about UPI payment scams, fake job offers, fake bank messages, WhatsApp scams, and fake customer care services.

- **Scam Message Analyzer:** Analyzes suspicious messages and classifies their risk level.

- **Health Endpoint:** Provides an application health check at `/health`.

- **Security Headers:** Adds HTTP security headers to application responses.



## Technology Stack



| Category | Technologies |

|---|---|

| Backend | Python, Flask |

| Frontend | HTML, CSS, JavaScript |

| Testing | Pytest |

| Security | Security headers, input validation, pip-audit |

| Production Server | Gunicorn |

| Containerization | Docker |

| CI/CD | Jenkins |

| Orchestration | Kubernetes |

| Deployment | Helm |

| Monitoring | Prometheus |

| Visualization & Alerts | Grafana |

| Source Control | Git, GitHub |



## Architecture



```text

Developer

&#x20;   |

&#x20;   v

&#x20;GitHub Repository

&#x20;   |

&#x20;   v

&#x20;Jenkins CI/CD Pipeline

&#x20;   |

&#x20;   +--> Checkout Source Code

&#x20;   |

&#x20;   +--> Check Python and Docker

&#x20;   |

&#x20;   +--> Install Dependencies

&#x20;   |

&#x20;   +--> Run Pytest

&#x20;   |

&#x20;   +--> Build Docker Image

&#x20;   |

&#x20;   +--> Deploy using Helm

&#x20;             |

&#x20;             v

&#x20;      Kubernetes Cluster

&#x20;             |

&#x20;             v

&#x20;      CyberShield Application

&#x20;        (3 Replicas)

&#x20;             |

&#x20;       +-----+------+

&#x20;       |            |

&#x20;       v            v

&#x20;   Prometheus    Health Endpoint

&#x20;       |

&#x20;       v

&#x20;    Grafana

&#x20;       |

&#x20;       v

&#x20;  Email Alerts

```



## CI/CD Pipeline



Jenkins automates the following stages:



1\. Checkout source code from GitHub.

2\. Verify Python and Docker installations.

3\. Check Docker Engine availability.

4\. Install Python dependencies.

5\. Execute automated tests using Pytest.

6\. Build a versioned Docker image.

7\. Deploy the application to Kubernetes using Helm.

8\. Verify the Kubernetes deployment rollout.



## Kubernetes Deployment



CyberShield is deployed to a local Kubernetes cluster using Docker Desktop.



Deployment features include:



- Three application replicas.

- Helm-based deployment management.

- Kubernetes health probes.

- Non-root container execution.

- Read-only root filesystem.

- Kubernetes Secret for the application secret key.

- Resource requests and limits.

- Horizontal Pod Autoscaling configuration.

- Persistent volume configuration.



## Monitoring and Alerting



Prometheus collects application metrics, including HTTP request counts and request durations.



Grafana provides dashboards for:



- HTTP request rate

- CPU usage

- Memory usage

- Application health



Grafana email alerting is configured to notify when monitored conditions trigger alerts.



## Run Locally



Clone the repository:



```bash

git clone https://github.com/Ramesh6532/cybershield.git

cd cybershield

```



Create a virtual environment:



```bash

python -m venv venv

```



Activate it in Git Bash:



```bash

source venv/Scripts/activate

```



Install dependencies:



```bash

python -m pip install -r requirements.txt

```



Set the application secret key:



```bash

export CYBERSHIELD\_SECRET\_KEY="replace-with-a-secure-random-secret"

```



Run the application:



```bash

python app.py

```



Open:



```text

http://localhost:5000

```



## Run Tests



```bash

pytest -v

```



## Security Audit



```bash

python -m pip install pip-audit

python -m pip\_audit -r requirements.txt

```



## Docker



Build the image:



```bash

docker build -t cybershield:latest .

```



Run the container:



```bash

docker run -d --name cybershield \\

&#x20; -p 5000:5000 \\

&#x20; -e CYBERSHIELD\_SECRET\_KEY="replace-with-a-secure-random-secret" \\

&#x20; cybershield:latest

```



Check application health:



```bash

curl http://localhost:5000/health

```



## Project Structure



```text

cybershield/

|

+-- app.py

+-- requirements.txt

+-- test\_app.py

+-- Dockerfile

+-- Jenkinsfile

+-- .dockerignore

|

+-- templates/

|   +-- index.html

|

+-- static/

|

+-- cybershield-chart/

&#x20;   +-- templates/

&#x20;   +-- values.yaml

```



## Learning Objectives



This project demonstrates practical experience with:



- Python application development

- Automated testing

- Docker image creation and security

- Jenkins CI/CD automation

- Kubernetes deployment and management

- Helm chart configuration

- Prometheus monitoring

- Grafana dashboards and alerting

- Git and GitHub workflows



## Future Improvements



- Additional URL and phishing detection capabilities.

- Improved security testing and validation.

- Public deployment after infrastructure and cost considerations.

- Additional monitoring and alerting capabilities.



---



**Project:** CyberShield  

**Repository:** https://github.com/Ramesh6532/cybershield

