# Continuous Integration Pipeline

A beginner-friendly Continuous Integration (CI) project that automates code quality checks and Python testing using **GitHub Actions**.

The pipeline runs automatically whenever code is pushed to the `main` branch or a pull request is created targeting `main`.

## Project Overview

This project demonstrates how CI helps developers identify errors early, maintain code quality, and validate changes before merging them into the main branch.

A small Python application is used to demonstrate automated testing, linting, and GitHub Actions workflows.

## Technologies Used

- **Python** – Application development
- **Pytest** – Automated testing
- **Ruff** – Code linting
- **Git & GitHub** – Version control
- **GitHub Actions** – CI automation
- **YAML** – Workflow configuration

## Project Structure

```text
continuous-integration-pipeline/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── app.py
├── test_app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Application Features

The Python application contains three functions:

1. **Disk Usage Calculator** – Calculates disk usage percentage and validates input.
2. **Service Status Checker** – Checks whether a service is running.
3. **Backup Size Calculator** – Calculates total backup file size and validates file sizes.

## Automated Testing

The project includes **7 automated test cases** using Pytest.

Tests cover:
- Normal disk usage calculation
- Zero disk usage
- Invalid disk space
- Running service status
- Stopped service status
- Backup size calculation
- Invalid backup file sizes

Run tests locally:

```bash
python -m pytest -v
```

## Code Quality

Ruff is used to identify code quality and formatting issues.

Run the linter:

```bash
python -m ruff check .
```

## GitHub Actions Workflow

The CI workflow performs the following steps:

1. Checks out the repository.
2. Sets up Python.
3. Installs project dependencies.
4. Runs Ruff linting.
5. Executes automated tests.
6. Generates a JUnit XML test report.
7. Uploads the test report as a GitHub Actions artifact.

## Branch Protection

The `main` branch is protected using GitHub Rulesets.

- Pull requests are required before merging.
- The `Lint and Test` status check must pass.
- Changes are validated before entering the main branch.

## CI Pipeline Results

- Automated tests: **7 passed**
- Ruff linting: **Passed**
- GitHub Actions: **Successful**
- JUnit XML report: **Generated and uploaded**

### Workflow Proof

- [Initial CI failure – Ruff import sorting](https://github.com/SaniaSaji/continuous-integration-pipeline/actions/runs/51999474317)
- [Successful CI run](https://github.com/SaniaSaji/continuous-integration-pipeline/actions/runs/52000498113)
- [CI run with automated test report](https://github.com/SaniaSaji/continuous-integration-pipeline/actions/runs/52001407391)

## What I Learned

Through this project, I gained practical experience with:

- Writing and executing automated tests.
- Integrating code quality checks into CI.
- Creating GitHub Actions workflows.
- Working with feature branches and pull requests.
- Configuring required status checks and branch protection.
- Generating and uploading automated test reports.

---

**Project developed by Sania Saji**

Aspiring Junior DevOps Engineer | Computer Science Engineering Student
