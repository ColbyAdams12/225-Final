pipeline {
    agent any

    environment {
        DOCKER_CREDENTIALS_ID = 'roseaw-dockerhub'
        DOCKER_IMAGE = 'cithit/adamscd5'
        IMAGE_TAG = "final-build-${BUILD_NUMBER}"
        GITHUB_URL = 'https://github.com/ColbyAdams12/225-final-project.git'
        KUBECONFIG = credentials('adamscd5-225')
    }

    stages {
        stage('Checkout') {
            steps {
                cleanWs()
                checkout([$class: 'GitSCM',
                    branches: [[name: '*/main']],
                    userRemoteConfigs: [[url: "${GITHUB_URL}"]]
                ])
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t ${DOCKER_IMAGE}:${IMAGE_TAG} .'
            }
        }

        stage('Unit Testing') {
            steps {
                sh 'docker run --rm ${DOCKER_IMAGE}:${IMAGE_TAG} pytest -v'
            }
        }

        stage('Code Quality Testing') {
            steps {
                sh 'docker run --rm ${DOCKER_IMAGE}:${IMAGE_TAG} flake8 main.py test_main.py'
            }
        }

        stage('Security Testing') {
            steps {
                sh 'docker run --rm ${DOCKER_IMAGE}:${IMAGE_TAG} bandit main.py'
            }
        }

        stage('Push Docker Image') {
            steps {
                script {
                    docker.withRegistry(
                        'https://registry.hub.docker.com',
                        "${DOCKER_CREDENTIALS_ID}"
                    ) {
                        docker.image("${DOCKER_IMAGE}:${IMAGE_TAG}").push()
                    }
                }
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                sh '''
                    sed "s/IMAGE_TAG/${IMAGE_TAG}/g" deployment-dev.yaml > deployment-final.yaml
                    kubectl apply -f deployment-final.yaml
                '''
            }
        }

        stage('Verify Deployment') {
            steps {
                sh '''
                    kubectl rollout status deployment/final-deployment --timeout=180s
                    kubectl get deployments
                    kubectl get pods
                    kubectl get services
                '''
            }
        }
    }

    post {
        success {
            echo 'CI/CD pipeline completed successfully!'
        }

        failure {
            echo 'Pipeline failed. Review the console output.'
        }
    }
}
