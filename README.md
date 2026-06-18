# AWS IAM Security Audit Tool

## Overview

AWS IAM Security Audit Tool is a Python-based security auditing utility that helps identify common AWS Identity and Access Management (IAM) security misconfigurations.

The tool uses the AWS SDK for Python (boto3) to connect to AWS and perform automated IAM security checks.

## Features

### MFA Audit

Detects IAM users that do not have Multi-Factor Authentication (MFA) enabled.

### Access Key Audit

Identifies IAM access keys older than 90 days.

### Administrator Access Audit

Detects IAM users with the AdministratorAccess policy attached.

## Technologies Used

* Python 3.13
* AWS IAM
* AWS CLI
* Boto3

## Project Structure

```text
aws-iam-audit-tool/
│
├── audit.py
├── requirements.txt
├── README.md
│
├── modules/
│   ├── __init__.py
│   ├── mfa_check.py
│   ├── accesskey_check.py
│   └── admin_check.py
│
└── venv/
```

## Prerequisites

* Python 3.13 or later
* AWS Account
* AWS CLI installed
* IAM user with read-only audit permissions

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd aws-iam-audit-tool
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

### Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure AWS credentials:

```bash
aws configure
```

Verify AWS access:

```bash
aws sts get-caller-identity
```

## Running the Tool

```bash
python audit.py
```

## Sample Output

```text
AWS IAM Security Audit
==============================

User: audit-user
Severity: HIGH
Issue: MFA not enabled
```

## Security Checks

| Check              | Description                                   |
| ------------------ | --------------------------------------------- |
| MFA Audit          | Identifies IAM users without MFA enabled      |
| Access Key Audit   | Detects access keys older than 90 days        |
| Admin Access Audit | Detects users with AdministratorAccess policy |

## Future Improvements

* Password Policy Audit
* CSV Report Export
* HTML Report Generation
* Risk Scoring
* Multi-Account Auditing
* AWS Security Hub Integration

## Learning Outcomes

This project demonstrates:

* AWS IAM auditing
* AWS API interaction using boto3
* Python automation
* Security assessment fundamentals
* Cloud security best practices

## Author

Developed as a cloud security learning project using AWS IAM and Python.
