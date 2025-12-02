pipeline {
    agent any

    environment {
        IMAGE_NAME = "zipgo-svc"
        IMAGE_TAG = "4"
        CONTAINER_NAME = "zipgo-flask"
        PORT = "12184"
    }

    stages {
        stage('Pre-check Docker') {
            steps {
                script {
                    try {
                        sh 'docker --version'
                    } catch (Exception e) {
                        error "Docker is not installed or not accessible!"
                    }
                }
            }
        }

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                sh "docker build -t ${IMAGE_NAME}:${IMAGE_TAG} ."
            }
        }

        stage('Run Container') {
            steps {
                script {
                    sh "docker rm -f ${CONTAINER_NAME} || true"
                    sh "docker run -d --name ${CONTAINER_NAME} -p ${PORT}:${PORT} ${IMAGE_NAME}:${IMAGE_TAG}"
                }
            }
        }

        stage('Verify Container') {
            steps {
                script {
                    sh "docker ps | grep ${CONTAINER_NAME}"
                    sh "curl http://localhost:${PORT}"
                }
            }
        }
    }

    post {
        success {
            echo 'Pipeline completed successfully!'
        }
        failure {
            echo 'Pipeline failed!'
        }
    }
}

