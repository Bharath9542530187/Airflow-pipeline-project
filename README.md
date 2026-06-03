# News ETL Pipeline using Apache Airflow on AWS

## Project Overview

This project implements an automated ETL (Extract, Transform, Load) pipeline using Python, Apache Airflow, AWS EC2, and Amazon S3.

The pipeline fetches live news data from NewsAPI, processes and transforms the data using Python, schedules the workflow using Apache Airflow, and stores the processed output in Amazon S3.

## Architecture

NewsAPI → Python → Apache Airflow (EC2) → Amazon S3

## Workflow

1. Extract live news data from NewsAPI.
2. Transform and clean the retrieved data using Python.
3. Schedule and orchestrate tasks using Apache Airflow.
4. Deploy Airflow on an AWS EC2 instance.
5. Store processed data in Amazon S3.

## Technologies Used

- Python
- Apache Airflow
- AWS EC2
- Amazon S3
- NewsAPI
- Pandas
- Boto3

## Features

- Automated ETL pipeline
- Scheduled workflow execution using Airflow DAGs
- Cloud deployment on AWS EC2
- Storage of processed news data in Amazon S3
- Modular and scalable architecture


## Learning Outcomes

- ETL Pipeline Development
- Workflow Orchestration with Apache Airflow
- AWS EC2 Deployment
- Amazon S3 Integration
- API Data Extraction
- Data Transformation using Python

## Author

Bharath
