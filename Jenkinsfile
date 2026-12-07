pipeline {
    agent any

    environment {
        DOCKER_IMAGE = "cyberfreek/git-python-app"
        CONTAINER_NAME = "jenkins-calc-app"
    }

    stages {
        stage('1. GitHub Source Code Checkout') {
            steps {
                checkout scm
                bat 'git status'
            }
        }

        stage('2. Python Code Validation') {
            steps {
                bat '''
                    docker run --rm -v "%WORKSPACE%:/app" -w /app python:3.11-slim sh -c "python --version && python -m py_compile app.py && python -c 'import app; assert app.add(10, 5) == 15; assert app.subtract(10, 5) == 5; assert app.multiply(10, 5) == 50; print(15, 5, 50)'"
                '''
            }
        }

        stage('3. Docker Image Build') {
            steps {
                bat '''
                    docker build -t %DOCKER_IMAGE%:%BUILD_NUMBER% -t %DOCKER_IMAGE%:latest .
                    docker images %DOCKER_IMAGE%
                '''
            }
        }

        stage('4. Docker Image Push to Docker Hub') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-creds',
                    usernameVariable: 'DOCKER_USER',
                    passwordVariable: 'DOCKER_PASS'
                )]) {
                    bat '''
                        echo %DOCKER_PASS% | docker login -u %DOCKER_USER% --password-stdin
                        docker push %DOCKER_IMAGE%:%BUILD_NUMBER%
                        docker push %DOCKER_IMAGE%:latest
                    '''
                }
            }
        }

        stage('5. Application Deployment') {
            steps {
                bat '''
                    docker stop %CONTAINER_NAME% 2>nul || exit /b 0
                    docker rm %CONTAINER_NAME% 2>nul || exit /b 0
                    docker run -d --name %CONTAINER_NAME% -p 8085:8080 -e APP_USER=cyberfreek -e APP_ENV=jenkins-prod %DOCKER_IMAGE%:%BUILD_NUMBER%
                '''
            }
        }

        stage('6. Build Verification') {
            steps {
                bat '''
                    ping -n 4 127.0.0.1 > nul
                    docker ps --filter "name=%CONTAINER_NAME%"
                    curl.exe -f http://localhost:8085
                '''
            }
        }
    }

    post {
        success {
            echo "Pipeline succeeded! Build #${env.BUILD_NUMBER} is live at http://localhost:8085"
        }
        failure {
            echo "Pipeline failed! Inspect the stage logs in Jenkins Console Output."
        }
    }
}
