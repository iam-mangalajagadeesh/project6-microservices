pipeline {
    agent any

    stages {

        stage('Clone Code') {
            steps {
                git 'https://github.com/iam-mangalajagadeesh/project6-microservices.git'
            }
        }

        stage('Build Docker Images') {
            steps {
                sh 'docker build -t jaggu25/user-service:latest ./user-service'
                sh 'docker build -t jaggu25/product-service:latest ./product-service'
            }
        }

        stage('Push Images to DockerHub') {
            steps {
                sh 'echo "$DOCKER_PASS" | docker login -u "$DOCKER_USER" --password-stdin'
                sh 'docker push jaggu25/user-service:latest'
                sh 'docker push jaggu25/product-service:latest'
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                sh 'kubectl apply -f k8s/'
            }
        }
    }
}
