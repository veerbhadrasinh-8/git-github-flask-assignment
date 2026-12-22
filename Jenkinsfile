pipeline {
  agent any
  options { disableConcurrentBuilds(); timestamps() }
  triggers { githubPush() }
  stages {
    stage('Checkout') { steps { checkout scm } }
    stage('Install') { steps { sh 'python3 -m venv .venv && .venv/bin/pip install -r requirements.txt' } }
    stage('Test') { steps { sh '.venv/bin/python -m unittest discover -v' } }
    stage('Deploy') { steps {
      sh 'rsync -a --delete --exclude=.git --exclude=.venv --exclude=node_modules ./ /opt/flask-backend/'
      sh 'cd /opt/flask-backend && python3 -m venv .venv && .venv/bin/pip install -r requirements.txt'
      sh 'sudo /usr/bin/systemctl restart flask-backend'
      sh 'sleep 3; curl --fail --retry 5 --retry-connrefused --retry-delay 2 http://127.0.0.1:5000/api/health'
    } }
  }
}
