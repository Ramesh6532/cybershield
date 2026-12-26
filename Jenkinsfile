
pipeline {
    agent any

    environment {
        DOCKER = 'C:\\Users\\Ramesh\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe'
        PYTHON = 'C:\\Users\\Ramesh\\AppData\\Local\\Programs\\Python\\Python314\\python.exe'
        KUBECTL = 'C:\\Users\\Ramesh\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\kubectl.exe'
        HELM = 'C:\\Users\\Ramesh\\AppData\\Local\\Microsoft\\WinGet\\Packages\\Helm.Helm_Microsoft.Winget.Source_8wekyb3d8bbwe\\windows-amd64\\helm.exe'
        KUBECONFIG = 'C:\\Users\\Ramesh\\.kube\\config'
        CYBERSHIELD_SECRET_KEY = credentials('cybershield-test-secret')
        IMAGE_TAG = "ci-${BUILD_NUMBER}"
    }

    stages {
        stage('Checkout') {
            steps {
                echo 'Checking out CyberShield source code'
                checkout scm
            }
        }

        stage('Check Python') {
            steps {
                bat '"%PYTHON%" --version'
            }
        }

        stage('Check Docker') {
            steps {
                bat '"%DOCKER%" --version'
            }
        }

        stage('Check Docker Engine') {
            steps {
                bat '"%DOCKER%" info'
            }
        }

        stage('Build Docker Image') {
            steps {
                bat '"%DOCKER%" build -t cybershield:%IMAGE_TAG% .'
            }
        }

        stage('Trivy Security Scan') {
            steps {
                bat '''
                    "C:\\Users\\Ramesh\\AppData\\Local\\Microsoft\\WinGet\\Packages\\AquaSecurity.Trivy_Microsoft.Winget.Source_8wekyb3d8bbwe\\trivy.exe" image --scanners vuln --severity HIGH,CRITICAL --ignore-unfixed cybershield:%IMAGE_TAG%
                '''
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                bat '''
                    set KUBECONFIG=%KUBECONFIG%
                    "%DOCKER%" images cybershield:%IMAGE_TAG%
                    "%HELM%" upgrade cybershield cybershield-chart -n cybershield --set image.tag=%IMAGE_TAG%
                    "%KUBECTL%" rollout status deployment/cybershield-cybershield-chart -n cybershield --timeout=180s
                '''
            }
        }

        stage('Install Dependencies') {
            steps {
                bat '"%PYTHON%" -m pip install -r requirements.txt'
            }
        }

        stage('Run Tests') {
            steps {
                bat '"%PYTHON%" -m pytest -v'
            }
        }

        stage('Build Docker Image') {
            steps {
                bat '"%DOCKER%" build -t cybershield:%IMAGE_TAG% .'
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                bat '''
                    set KUBECONFIG=%KUBECONFIG%
                    "%DOCKER%" images cybershield:%IMAGE_TAG%
                    "%HELM%" upgrade cybershield cybershield-chart -n cybershield --set image.tag=%IMAGE_TAG%
                    "%KUBECTL%" rollout status deployment/cybershield-cybershield-chart -n cybershield --timeout=180s
                '''
            }
        }
    }
}
