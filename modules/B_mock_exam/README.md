# Module B – Mock Exam Scenarios

This module provides a rigorous set of mock examination scenarios, designed to simulate the depth and breadth of technical challenges encountered in FAANG/MANGA-level DevOps and SRE interviews. Each exam is structured to test critical thinking, problem-solving, and practical application of advanced concepts across various domains, ensuring candidates are thoroughly prepared for high-stakes technical assessments.

## Table of Contents

1.  [Overview](#overview)
2.  [Exam Scenarios](#exam-scenarios)
3.  [Running an Exam](#running-an-exam)
4.  [Exam Structure](#exam-structure)

---

## 1. Overview
Each mock exam is a self-contained environment, comprising detailed `instructions.md`, a `start_exam.sh` script to initiate a timed session, and a `starter/` workspace (including relevant tests and baseline configurations). These scenarios are crafted to evaluate proficiency in key DevOps areas.

## 2. Exam Scenarios

*   [**Exam 01:** Web Service, Docker, Terraform & Kubernetes](./exam_01/)
    *   Focus: Comprehensive infrastructure deployment and application orchestration.
*   [**Exam 02:** Log Pipeline, S3 & CI Pipeline](./exam_02/)
    *   Focus: Data ingestion, storage, and automated continuous integration workflows.
*   [**Exam 03:** GitOps with ArgoCD & Kustomize](./exam_03/)
    *   Focus: Declarative infrastructure management and application delivery.
*   [**Exam 04:** Infrastructure as Code (IaC) Security](./exam_04/)
    *   Focus: Secure configuration and best practices for IaC.
*   [**Exam 05:** Advanced CI/CD with Jenkins](./exam_05/)
    *   Focus: Complex CI/CD pipeline design, optimization, and management.
*   [**Exam 06:** Cloud Networking & Peering](./exam_06/)
    *   Focus: Advanced cloud network topologies, connectivity, and security.
*   [**Exam 07:** SRE & Observability](./exam_07/)
    *   Focus: Site Reliability Engineering principles, monitoring, logging, and tracing.
*   [**Exam 08:** Container Image Security](./exam_08/)
    *   Focus: Best practices for securing container images throughout their lifecycle.
*   [**Exam 09:** Linux Systems Debugging](./exam_09/)
    *   Focus: Advanced troubleshooting and performance analysis on Linux systems.
*   [**Exam 10:** Serverless Architecture (Lambda, API Gateway, DynamoDB)](./exam_10/)
    *   Focus: Designing, deploying, and managing serverless applications. (Tests located in `./exam_10/tests`)

## 3. Running an Exam

To begin any exam, navigate to its respective directory and execute the `start_exam.sh` script:

```bash
cd modules/B_mock_exam/exam_XX
./start_exam.sh
```

## 4. Exam Structure
Each exam directory typically contains:
*   `instructions.md`: Detailed problem statement and requirements.
*   `start_exam.sh`: Script to initialize the exam environment and start a timer.
*   `starter/`: Initial project files, configurations, and sometimes test cases to begin work.
