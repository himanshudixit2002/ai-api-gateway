<div align="center">
  
# 🛡️ AI-Powered API Security & Anomaly Gateway

[![Java](https://img.shields.io/badge/Java-17-orange.svg)](https://java.oracle.com/)
[![Spring Boot](https://img.shields.io/badge/Spring%20Boot-3.1.5-brightgreen.svg)](https://spring.io/projects/spring-boot)
[![Python](https://img.shields.io/badge/Python-3.10-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100.0-009688.svg)](https://fastapi.tiangolo.com/)
[![Apache Kafka](https://img.shields.io/badge/Apache%20Kafka-7.4-black.svg)](https://kafka.apache.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-336791.svg)](https://www.postgresql.org/)
[![Docker](https://img.shields.io/badge/Docker-Enabled-2496ED.svg)](https://www.docker.com/)

*An intelligent, microservices-based API Gateway that detects malicious traffic and anomalies in real-time using Machine Learning.*

</div>

---

## 📖 Overview

The **AI-Powered API Security & Anomaly Gateway** is a production-ready infrastructure that sits in front of your microservices, capturing all incoming HTTP traffic. It streams request metadata (IP, size, duration, status, URI) via **Apache Kafka** to a highly-optimized **Python ML microservice**. Using an **Isolation Forest** model, the ML engine evaluates the traffic in real-time to detect anomalous patterns (such as DDoS attempts, scraping, or probing) and logs the threat scores for security auditing.

---

## ✨ Key Features

- **🚀 High-Performance Routing**: Java Spring Boot gateway to process high-throughput API traffic.
- **🧠 Real-Time AI Threat Detection**: Scikit-Learn's Isolation Forest model deployed via FastAPI to score requests instantly.
- **⚡ Event-Driven Architecture**: Fully decoupled utilizing Apache Kafka for asynchronous log streaming.
- **📊 Persistent Security Auditing**: PostgreSQL database integration for long-term storage of anomalies and request metadata.
- **🐳 Containerized & Orchestrated**: Effortless one-click local deployment using Docker Compose.
- **🔄 CI/CD Ready**: Integrated GitHub Actions workflow for building and pushing Docker images automatically.

---

## 🏗️ Architecture

```mermaid
graph TD
    Client((Client)) --> |HTTP Requests| Gateway[Java Spring Boot API Gateway]
    Gateway --> |Proxies to| Upstream[Upstream Services]
    Gateway --> |Produces Request Logs| Kafka[(Apache Kafka)]
    Kafka --> |Consumes Logs| MLService[Python FastAPI ML Engine]
    MLService --> |Analyzes Anomaly Score| MLService
    MLService --> |Saves to| DB[(PostgreSQL Database)]
```

---

## 🛠️ Tech Stack

### API Gateway (Backend)
- **Java 17** & **Spring Boot 3.1.5**
- **Spring Kafka** (Event Producer)
- **Jackson** (JSON Serialization)

### ML Engine (AI Microservice)
- **Python 3.10**
- **FastAPI** & **Uvicorn**
- **Scikit-Learn** (Isolation Forest Algorithm)
- **kafka-python-ng** (Event Consumer)
- **SQLAlchemy** (ORM) & **psycopg2**

### Infrastructure & DevOps
- **Apache Kafka** & **Zookeeper**
- **PostgreSQL 15**
- **Docker** & **Docker Compose**
- **GitHub Actions** (CI/CD)

---

## 🚀 Getting Started

### Prerequisites
- [Docker](https://www.docker.com/get-started) and [Docker Compose](https://docs.docker.com/compose/install/) installed.
- (Optional) Java 17 and Maven if running the gateway locally outside Docker.
- (Optional) Python 3.10 if running the ML service locally outside Docker.

### 1. Clone & Spin up the infrastructure

Launch the entire stack (Zookeeper, Kafka, Postgres, Gateway, ML Engine) with a single command:

```bash
docker-compose up -d --build
```

This will:
1. Start PostgreSQL on port `5432` and initialize the schema.
2. Start Zookeeper on port `2181` and Kafka on port `9092`.
3. Build and deploy the **Java Gateway** on `http://localhost:8080`.
4. Build and deploy the **Python ML Engine** on `http://localhost:8000`.

### 2. Verify Services are Running

Check the status of your containers:
```bash
docker-compose ps
```

Check the health of the ML service:
```bash
curl http://localhost:8000/health
```

### 3. Generate Traffic & Test Detection

Send a standard request to the Gateway:
```bash
curl -X GET http://localhost:8080/api/hello
```

Send a large anomalous payload to trigger a high anomaly score:
```bash
curl -X POST http://localhost:8080/api/data \
     -H "Content-Type: application/json" \
     -d '{"data": "malicious_payload_simulated_here_with_a_huge_body_size_to_trigger_anomalies_and_delay"}'
```

### 4. Check the Database for Results

Connect to the Postgres database to view the threat scores assigned by the AI:
```bash
docker exec -it <postgres_container_name> psql -U admin -d securitydb
```
```sql
SELECT method, uri, duration_ms, body_size, anomaly_score, is_anomaly FROM api_requests ORDER BY timestamp DESC LIMIT 5;
```

---

## 📁 Directory Structure

```text
ai-api-gateway/
├── docker-compose.yml           # Complete container orchestration
├── .github/workflows/deploy.yml # CI/CD Pipeline
├── postgres-init/init.sql       # Database schema initialization
├── gateway-service/             # Java Spring Boot API Gateway
│   ├── pom.xml
│   ├── Dockerfile
│   └── src/main/java/...
└── ml-service/                  # Python AI Threat Detection Service
    ├── requirements.txt
    ├── Dockerfile
    ├── main.py
    └── ml_model.py
```

---

## 🔮 Future Enhancements

- [ ] **Dynamic Model Retraining**: Set up a CRON job to retrain the Isolation Forest model periodically on historical Postgres data.
- [ ] **Rate Limiting & IP Banning**: Automatically block IPs at the Gateway level if their anomaly score crosses a critical threshold.
- [ ] **Dashboarding**: Integrate Grafana or Kibana to visualize Kafka streams and threat logs in real-time.
- [ ] **Authentication**: Add JWT validation filter to the gateway for secure endpoint access.

---
<div align="center">
<i>Architected with ❤️ for Secure, Intelligent APIs.</i>
</div>
