
pipeline {
    agent any

    options {
        timestamps()
        disableConcurrentBuilds()
    }

    environment {
        APP_NAME = 'python-appengine-cicd'
        APP_ENV = 'development'
        GCP_PROJECT_ID = 'ranjith-project-515105'
    }

    stages {

        stage('Checkout') {
            steps {
                echo 'Checking out source code from GitHub'
                checkout scm
            }
        }

        stage('Python Setup') {
            steps {
                echo 'Checking Python version'

                sh '''
                    python3 --version
                    python3 -m venv .venv
                    .venv/bin/python -m pip install -r requirements.txt
                '''
            }
        }

        stage('Code Validation') {
            steps {
                echo 'Validating Python source code'

                sh '''
                    .venv/bin/python -m py_compile main.py
                '''
            }
        }

        stage('Unit Testing') {
            steps {
                echo 'Running Python test cases'

                sh '''
                    .venv/bin/python -m pytest -v tests/
                '''
            }
        }

        stage('Deploy to App Engine') {
            steps {
                echo 'Deploying application to Google App Engine'

                sh '''
                    gcloud app deploy app.yaml \
                        --project="$GCP_PROJECT_ID" \
                        --version="jenkins-${BUILD_NUMBER}" \
                        --quiet
                '''
            }
        }
    }

    post {
        success {
            echo 'Python CI/CD Pipeline completed successfully!'
        }

        failure {
            echo 'Python CI/CD Pipeline failed!'
        }

        always {
            echo 'Pipeline execution completed.'
        }
    }
}
