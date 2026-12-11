# Her Inner Bloom – CI/CD Project

## Project Overview

Her Inner Bloom is a simple REST API built using Python and Flask. This project demonstrates basic DevOps practices, including containerization with Docker, automated testing with pytest, and Continuous Integration using GitHub Actions.

## Technologies Used

- Python 3.12
- Flask
- Docker
- Git
- GitHub
- Pytest
- GitHub Actions

## Project Features

- Flask-based REST API.
- Homepage endpoint returning JSON data.
- Health-check endpoint.
- Docker containerization.
- Automated testing using pytest.
- Continuous Integration using GitHub Actions.

## API Endpoints

| Endpoint | Description |
|---|---|
| `/` | Returns application information. |
| `/health` | Returns application health status. |

## Run Locally

Clone the repository:

```bash
git clone https://github.com/Rifana22/her-inner-bloom-cicd.git
```

Navigate to the project directory:

```bash
cd her-inner-bloom-cicd
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Open your browser:

- http://127.0.0.1:5000
- http://127.0.0.1:5000/health

## Docker Setup

Build the Docker image:

```bash
docker build -t her-inner-bloom .
```

Run the container:

```bash
docker run -d -p 5000:5000 --name her-inner-bloom-container her-inner-bloom
```

Access the application at:

http://localhost:5000

## Automated Testing

Run automated tests using:

```bash
python -m pytest
```

The project includes tests for:

- Homepage response.
- Health endpoint response.

## Continuous Integration

GitHub Actions is used to implement Continuous Integration.

Whenever code is pushed to the `main` branch or a pull request targets `main`, the workflow:

1. Checks out the repository.
2. Sets up Python 3.12.
3. Installs project dependencies.
4. Executes automated tests using pytest.

The workflow reports whether the tests pass or fail.

## Project Structure

```text
her-inner-bloom-cicd/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── tests/
│   └── test_app.py
│
├── app.py
├── Dockerfile
├── requirements.txt
├── .gitignore
└── README.md
```

## Project Status

- Flask API: Completed
- Docker containerization: Completed
- Git and GitHub integration: Completed
- Automated testing: Completed
- GitHub Actions CI pipeline: Completed
- Continuous Deployment: Not implemented

## Author

Created as a beginner DevOps portfolio project to demonstrate practical knowledge of Python, Flask, Docker, Git, GitHub Actions, and automated testing.