# DevOps Assignment 3

## Student Information
- Name: Jaudat Ullah Khan
- Registration: FA23-BSE-004
- Course: CSC418 - DevOps for Cloud Computing

## Project Overview
The Assignment Submission Portal is a Flask application that
validates and stores student assignment submissions using SQLite.
Jenkins automates testing and report generation.

## Requirements
- Docker Desktop
- Python
- Git and GitHub
- Jenkins Controller and Agent

## Run Locally
1. Install dependencies: python -m pip install -r requirements.txt
2. Start the application: python app.py
3. Open http://localhost:5000
4. Run tests: python -m pytest test_app.py -v

## Jenkins Setup
1. Create separate Docker containers for Controller and Agent.
2. Configure separate persistent volumes and a Docker network.
3. Configure CPU and memory limits for both containers.
4. Set Controller executors to zero.
5. Create Agent node fa23-bse-004-linux with one executor.
6. Set the Agent label to fa23-bse-004-linux.
7. Build the custom Agent image using:
   docker build -f Dockerfile.agent -t fa23-bse-004-agent-image .
8. Connect the Agent to the Controller using its inbound secret.
9. Create pipeline job fa23-bse-004-assignment-pipeline.
10. Select Pipeline script from SCM and configure the GitHub repository.
11. Set the branch to main and script path to Jenkinsfile.

## Pipeline Stages
1. Checkout
2. Environment Check
3. Install Dependencies
4. Test
5. Generate Report
6. Archive Artifacts
7. Send Report

## Automatic Trigger
SCM polling detects GitHub repository changes automatically.

## Report Receiver
Start the local report receiver outside Docker:
python receiver.py

The receiver listens on port 5001.
Jenkins sends reports to:
http://host.docker.internal:5001/report

## Test Cases
- Valid assignment submission
- Missing registration number
- Invalid submission URL

Failed tests mark the build as failed without preventing
report generation, archiving or delivery.

## Build Artifacts
- pytest-results.xml
- test-report.json
