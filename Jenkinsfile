pipeline {
  agent any
  stages {
    stage('Informations') {
      steps {
        sh 'git rev-parse HEAD'
        sh 'python3 --version'
      }
    }
    stage('Tests') {
      steps {
        sh 'python3 -m unittest discover -s tests -v'
      }
    }
  }
}
