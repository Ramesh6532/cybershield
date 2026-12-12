pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Checking out CyberShield source code'
                checkout scm
            }
        }

        stage('Check Python') {
            steps {
                bat '"C:\\Users\\Ramesh\\AppData\\Local\\Programs\\Python\\Python314\\python.exe" --version'
            }
        }

        stage('Check Docker') {
            steps {
                bat '"C:\\Users\\Ramesh\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe" --version'
            }
        }

        stage('Check Docker Engine') {
           steps {
               bat '"C:\\Users\\Ramesh\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe" info'
           }
        }

        stage('Install Dependencies') {
            steps {
                bat '"C:\\Users\\Ramesh\\AppData\\Local\\Programs\\Python\\Python314\\python.exe" -m pip install -r requirements.txt'
            }
        }

        stage('Run Tests') {
            steps {
                bat '"C:\\Users\\Ramesh\\AppData\\Local\\Programs\\Python\\Python314\\python.exe" -m pytest -v'
            }
        }
        stage('Build Docker Image') {
            steps {
                bat '"C:\\Users\\Ramesh\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe" build -t cybershield:ci .'
            }
        }
    }
}