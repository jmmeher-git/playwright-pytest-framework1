pipeline {
  agent any

  environment {
    BASE_URL     = credentials('base-url')
    APP_USERNAME = credentials('app-username')
    APP_PASSWORD = credentials('app-password')
  }

  stages {
    stage('Checkout from GitHub') {
      steps {
        git branch: 'main', url: 'https://github.com/jmmeher-git/playwright-pytest-framework1.git'
      }
    }
    stage('Install Dependencies') {
      steps {
        bat 'python -m pip install -r requirements.txt'
        bat 'python -m playwright install chromium'
      }
    }
    stage('Run Playwright Tests') {
      steps {
        bat 'python -m pytest --tracing=retain-on-failure --junitxml=report.xml'
      }
    }
  }

  post {
    always {
      junit 'report.xml'
      archiveArtifacts artifacts: 'test-results/**', allowEmptyArchive: true
    }
  }
}